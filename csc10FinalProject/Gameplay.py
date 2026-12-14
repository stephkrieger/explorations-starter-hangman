
import tkinter as tk
import random
import FinalPage
import Scoring
import WelcomePage

wrong_guesses = 0
max_attempts = 5

word_bank = ["survive", "hangman", "neilson", "smithie", "gardens", "college"]

TOTAL_SECONDS = 30


def create_secret_word():
    return random.choice(word_bank).upper()


def create_hidden_word(secret_word):
    hidden_word = []
    for letter in secret_word:
        hidden_word.append("_")
    return hidden_word


def check_guess(secret_word, guess):
    return guess in secret_word


def reveal_letter(secret_word, hidden_word, guess):
    for i in range(len(secret_word)):
        if secret_word[i] == guess:
            hidden_word[i] = guess
    return hidden_word


def already_guessed(guess, guessed_letters):
    return guess in guessed_letters


def add_guess(guess, guessed_letters):
    guessed_letters.append(guess)


def punish_bob():
    global wrong_guesses
    if wrong_guesses < max_attempts:
        wrong_guesses += 1
    return wrong_guesses


def get_attempts_left():
    return max(0, max_attempts - wrong_guesses)


def player_won(hidden_word):
    return "_" not in hidden_word


def player_lost():
    return wrong_guesses >= max_attempts


def reset_game():
    global wrong_guesses
    wrong_guesses = 0


def start_game():
    reset_game()
    secret_word = create_secret_word()
    hidden_word = create_hidden_word(secret_word)
    guessed_letters = []
    return secret_word, hidden_word, guessed_letters


def create_gameplay(root, restart_game=None):
    """Creates the gameplay screen."""

    secret_word, hidden_word, guessed_letters = start_game()

    list_of_buttons = {}
    timer_id = None
    game_over = False

    game_frame = tk.Frame(root, bg="gray")
    game_frame.pack(fill="both", expand=True)

    # Title
    title_label = tk.Label(
        game_frame,
        text="Save Bob.",
        font=("Courier", 48, "bold"),
        bg="gray",
        fg="#8a0303"
    )
    title_label.pack(pady=15)

    # Bob display 
#     bob_label = tk.Label(
#         game_frame,
#         text="BOB",
#         font=("Courier", 30, "bold"),
#         bg="gray",
#         fg="#8a0303"
#     )
#     bob_label.pack(pady=5)
    bob = WelcomePage.extra_art(game_frame)


    bob_status = tk.Label(
        game_frame,
        text="Help Bob by guessing the word!",
        font=("Courier", 16),
        bg="gray",
        fg="#222222"
    )
    bob_status.pack(pady=5)

    # Hidden word
    word_label = tk.Label(
        game_frame,
        text=" ".join(hidden_word),
        font=("Courier", 36, "bold"),
        bg="gray",
        fg="#222222"
    )
    word_label.pack(pady=15)

    # Attempts remaining
    attempts_label = tk.Label(
        game_frame,
        text=f"Attempts left: {get_attempts_left()}",
        font=("Courier", 20, "bold"),
        bg="gray",
        fg="#8a0303"
    )
    attempts_label.pack(pady=5)

    # Guessed letters
    guessed_label = tk.Label(
        game_frame,
        text="Guessed letters: None",
        font=("Courier", 16),
        bg="gray",
        fg="#222222"
    )
    guessed_label.pack(pady=5)

    # Timer
    timer_label = tk.Label(
        game_frame,
        text=f"Time left: {TOTAL_SECONDS}",
        font=("Courier", 20, "bold"),
        bg="gray",
        fg="#8a0303"
    )
    timer_label.pack(pady=5)

    # Instructions
    instructions_label = tk.Label(
        game_frame,
        text="Choose a letter:",
        font=("Courier", 18),
        bg="gray",
        fg="#222222"
    )
    instructions_label.pack(pady=5)

    def stop_timer():
        nonlocal timer_id

        if timer_id is not None:
            root.after_cancel(timer_id)
            timer_id = None

    def finish_game(won):
        nonlocal game_over

        if game_over:
            return

        game_over = True
        stop_timer()

        if won:
            Scoring.record_win()
        else:
            Scoring.record_loss(root)

        game_frame.destroy()

        FinalPage.create_window_final(
            root, won, secret_word, restart_game
        )

    def countdown(seconds_left):
        nonlocal timer_id

        if game_over or not game_frame.winfo_exists():
            return

        if seconds_left <= 0:
            timer_label.config(text="Time left: 0")
            timer_id = None
            finish_game(False)
            return

        timer_label.config(text=f"Time left: {seconds_left}")
        timer_id = root.after(
            1000, countdown, seconds_left - 1
        )

    def reset_timer():
        stop_timer()
        countdown(TOTAL_SECONDS)

    def Guess(guess):
        """Checks the player's guess."""

        if game_over:
            return

        if already_guessed(guess, guessed_letters):
            return

        add_guess(guess, guessed_letters)

        btn = list_of_buttons[guess]
        btn.config(state=tk.DISABLED)

        if check_guess(secret_word, guess):
            btn.config(bg="gray", fg="black")

            reveal_letter(secret_word, hidden_word, guess)

            bob_status.config(
                text="Good guess! Bob is safe for now."
            )

            reset_timer()

        else:
            btn.config(bg="#555555", fg="white")

            punish_bob()

            bob_status.config(
                text="Wrong guess! Bob is running out of chances."
            )

        # Update the screen
        word_label.config(text=" ".join(hidden_word))

        attempts_label.config(
            text=f"Attempts left: {get_attempts_left()}"
        )

        guessed_label.config(
            text="Guessed letters: " + ", ".join(guessed_letters)
        )

        # Check if the player won or lost
        if player_won(hidden_word):
            finish_game(True)

        elif player_lost():
            finish_game(False)

    # Create keyboard
    keyboard_frame = tk.Frame(game_frame, bg="gray")
    keyboard_frame.pack(pady=10)

    rows = [
        ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
        ["Z", "X", "C", "V", "B", "N", "M"]
    ]

    for row_letters in rows:
        row_frame = tk.Frame(keyboard_frame, bg="gray")
        row_frame.pack(pady=3)

        for letter in row_letters:
            btn = tk.Button(
                row_frame,
                text=letter,
                font=("Courier", 16, "bold"),
                width=3,
                height=1,
                bg="#8a0303",
                fg="black",
                activebackground="#8a0303",
                relief="ridge",
                bd=3,
                cursor="hand2",
                command=lambda l=letter: Guess(l)
            )

            btn.pack(side=tk.LEFT, padx=3)
            list_of_buttons[letter] = btn

    # Hint button
    def use_hint():
        unguessed_letters = [
            letter for letter in set(secret_word)
            if letter not in guessed_letters
        ]

        if unguessed_letters:
            hint_letter = random.choice(unguessed_letters)
            Guess(hint_letter)

        if not game_over:
            hint_button.config(
                state=tk.DISABLED,
                bg="gray",
                fg="#333333"
            )

    hint_button = tk.Button(
        game_frame,
        text="Hint",
        font=("Courier", 18, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        command=use_hint
    )
    hint_button.pack(pady=8)

    # Retry button
    def retry_game():
        stop_timer()
        game_frame.destroy()

        if restart_game is not None:
            restart_game()
        else:
            create_gameplay(root)

    retry_button = tk.Button(
        game_frame,
        text="Retry",
        font=("Courier", 16, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        command=retry_game
    )
    retry_button.pack(pady=5)

    # Exit button
    ExitButton(game_frame, root)

    # Start timer
    countdown(TOTAL_SECONDS)


def ExitButton(parent_frame, root):
    """Creates the exit button."""

    exit_button = tk.Button(
        parent_frame,
        text="Exit",
        font=("Courier", 16, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=8,
        cursor="hand2",
        command=root.destroy
    )

    exit_button.pack(pady=5)
