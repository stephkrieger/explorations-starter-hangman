#Gameplay File

import tkinter as tk
import random
import FinalPage
import Scoring

wrong_guesses = 0
max_attempts = 5

word_bank = ["survive", "hangman", "neilson", "smithie", "gardens", "college"]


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

    title_label.pack(pady=30)

    # Hidden word
    word_label = tk.Label(
        game_frame,
        text=" ".join(hidden_word),
        font=("Courier", 36, "bold"),
        bg="gray",
        fg="#222222"
    )

    word_label.pack(pady=25)

    # Attempts remaining
    attempts_label = tk.Label(
        game_frame,
        text=f"Attempts left: {get_attempts_left()}",
        font=("Courier", 20, "bold"),
        bg="gray",
        fg="#8a0303"
    )

    attempts_label.pack(pady=10)

    # Guessed letters
    guessed_label = tk.Label(
        game_frame,
        text="Guessed letters: None",
        font=("Courier", 18),
        bg="gray",
        fg="#222222"
    )

    guessed_label.pack(pady=10)

    # Instructions
    instructions_label = tk.Label(
        game_frame,
        text="Enter one letter at a time:",
        font=("Courier", 18),
        bg="gray",
        fg="#222222"
    )

    instructions_label.pack(pady=15)

    # Guess entry
    guess_entry = tk.Entry(
        game_frame,
        font=("Courier", 24),
        width=5,
        justify="center"
    )

    guess_entry.pack(pady=10)

    def Guess():
        """Checks the player's guess."""

        guess = guess_entry.get().upper()
        guess_entry.delete(0, tk.END)

        if len(guess) != 1 or not guess.isalpha():
            return

        if already_guessed(guess, guessed_letters):
            return

        add_guess(guess, guessed_letters)

        if check_guess(secret_word, guess):
            reveal_letter(secret_word, hidden_word, guess)
        else:
            punish_bob()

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
            Scoring.record_win()

            game_frame.destroy()
            FinalPage.create_window_final(
                root, True, secret_word, restart_game
            )

        elif player_lost():
            Scoring.record_loss(root)

            game_frame.destroy()
            FinalPage.create_window_final(
                root, False, secret_word, restart_game
            )

    # Guess button
    guess_button = tk.Button(
        game_frame,
        text="Guess",
        font=("Courier", 20, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        command=Guess
    )

    guess_button.pack(pady=15)

    # Allow Enter key to submit a guess
    guess_entry.bind("<Return>", lambda event: Guess())

    # Exit button
    ExitButton(game_frame, root)

    guess_entry.focus_set()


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

    exit_button.pack(pady=20)
