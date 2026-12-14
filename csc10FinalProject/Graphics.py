
import os
import random
import tkinter as tk
from tkinter import messagebox
from unittest.mock import patch

import FinalPage
import Gamplay as Gameplay
import WecomePage
import Scoring

root = tk.Tk()
root.title("Hangman")

# Color settings
bob_background = "#432C16"
background = "gray"
keyboard_background = "#8a0303"
correct_guess_key = "gray"
key_color = "#8a0303"
font_color = "black"

list_of_buttons = {}

# Game and timer globals
letter_boxes = []
current_word = ""
hidden_word = []
guessed_letters = []

TOTAL_SECONDS = 10

timer_canvas = None
clock_arc = None
timer_text = None
timer_id = None

game_finished = False

# Bob and bone saw image frames and canvas globals
art_canvas = None
bob_canvas_img = None
saw_img = None
saw_canvas_img = None

bob_frames = [
    ("Bob.png", 0, 0),
    ("Bob_left_arm_missing.png", 0, 0),
    ("botharms_leftleg_missing.png", 0, 0),
    ("Section 2(8).png", 0, 0),
    ("everything_missing.png", 0, 0),
]

loaded_bob_images = []

BOB_BOX_WIDTH = 400
BOB_BOX_HEIGHT = 400


def preload_images():
    """Load all images."""

    global BOB_BOX_WIDTH, BOB_BOX_HEIGHT, saw_img

    loaded_bob_images.clear()

    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )

    saw_path = os.path.join(
        script_dir,
        "bone_saw.png"
    )

    saw_img = tk.PhotoImage(
        file=saw_path
    ).subsample(2)

    max_w, max_h = 0, 0

    for filename, _, _ in bob_frames:

        img_path = os.path.join(
            script_dir,
            filename
        )

        img = tk.PhotoImage(file=img_path)

        loaded_bob_images.append(img)

        max_w = max(max_w, img.width())
        max_h = max(max_h, img.height())

    BOB_BOX_WIDTH = max_w + 20
    BOB_BOX_HEIGHT = max_h + 20


def create_window_graphics():
    """Creates the gameplay screen."""

    global current_word, hidden_word, guessed_letters
    global game_finished

    game_finished = False

    list_of_buttons.clear()
    letter_boxes.clear()

    current_word, hidden_word, guessed_letters = (
        Gameplay.start_game()
    )

    root.title("Hangman")

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    root.geometry(
        f"{screen_width}x{screen_height}"
    )

    root.attributes("-fullscreen", True)

    root.bind(
        "<Escape>",
        lambda event: root.attributes(
            "-fullscreen", False
        )
    )

    preload_images()

    bg_frame = tk.Frame(
        root,
        bg="gray"
    )

    bg_frame.pack(
        fill="both",
        expand=True
    )

    title_canvas = tk.Canvas(
        bg_frame,
        width=800,
        height=140,
        bg="gray",
        highlightthickness=0
    )

    title_canvas.pack(pady=15)

    extra_art(bg_frame)
    create_letter_boxes(bg_frame, current_word)
    create_keyboard(bg_frame)
    timer_art(bg_frame)
    hint_button(bg_frame)


def retry_game():
    """Restarts the game and resets the graphics."""

    global timer_id

    # Stops the previous timer
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None

    # Clears the previous game's graphics
    list_of_buttons.clear()
    letter_boxes.clear()

    # Removes the previous screen
    for widget in root.winfo_children():
        widget.destroy()

    # Creates a fresh gameplay screen
    create_window_graphics()


def trigger_blood_splatter():
    """Creates blood splatters for incorrect guesses."""

    if art_canvas is None:
        return

    if not art_canvas.winfo_exists():
        return

    canvas = art_canvas

    center_x = BOB_BOX_WIDTH // 2
    center_y = BOB_BOX_HEIGHT // 2

    shades = [
        "#8a0303",
        "#a80000",
        "#660000",
        "#b30000"
    ]

    particles = []

    for _ in range(28):

        x = center_x + random.randint(-25, 25)
        y = center_y + random.randint(-25, 25)

        r = random.randint(4, 11)
        color = random.choice(shades)

        vx = random.uniform(-11, 11)
        vy = random.uniform(-12, 6)

        drop_id = canvas.create_oval(
            x - r,
            y - r,
            x + r,
            y + r,
            fill=color,
            outline=""
        )

        particles.append([drop_id, vx, vy])

    def animate_step(step):
        """Animates the blood particles."""

        if not canvas.winfo_exists():
            return

        if step >= 18:

            for drop_id, _, _ in particles:
                canvas.delete(drop_id)

            return

        for p in particles:

            drop_id, vx, vy = p

            canvas.move(drop_id, vx, vy)

            p[1] *= 0.88
            p[2] += 1.1

        root.after(
            25,
            animate_step,
            step + 1
        )

    animate_step(0)


def update_bob_images(stage):
    """Updates Bob's image after incorrect guesses."""

    if stage < len(loaded_bob_images):

        _, offset_x, offset_y = bob_frames[stage]

        art_canvas.itemconfig(
            bob_canvas_img,
            image=loaded_bob_images[stage]
        )

        art_canvas.coords(
            bob_canvas_img,
            (BOB_BOX_WIDTH // 2) + offset_x,
            (BOB_BOX_HEIGHT // 2) + offset_y
        )

        if stage > 0:
            trigger_blood_splatter()


def extra_art(parent_frame):
    """Creates Bob, the bone saw, and the surrounding box."""

    global art_canvas, bob_canvas_img, saw_canvas_img

    art_canvas = tk.Canvas(
        parent_frame,
        width=BOB_BOX_WIDTH,
        height=BOB_BOX_HEIGHT,
        bg="dark gray",
        highlightbackground="#8a0303",
        highlightthickness=5
    )

    art_canvas.place(
        relx=0.5,
        rely=0.36,
        anchor=tk.CENTER
    )

    bob_canvas_img = art_canvas.create_image(
        BOB_BOX_WIDTH // 2,
        BOB_BOX_HEIGHT // 2,
        anchor=tk.CENTER
    )

    update_bob_images(0)

    saw_canvas_img = art_canvas.create_image(
        10,
        10,
        image=saw_img,
        anchor=tk.NW
    )


def on_key_press(letter):
    """Checks whether the selected letter is correct."""

    global hidden_word

    if game_finished:
        return

    if Gameplay.already_guessed(
        letter,
        guessed_letters
    ):
        return

    Gameplay.add_guess(
        letter,
        guessed_letters
    )

    btn = list_of_buttons.get(letter)

    if btn:
        btn.config(state=tk.DISABLED)

    if Gameplay.check_guess(current_word, letter):

        if btn:
            btn.config(bg=correct_guess_key)

        hidden_word = Gameplay.reveal_letter(
            current_word,
            hidden_word,
            letter
        )

        for i, char in enumerate(hidden_word):

            if char != "_" and letter_boxes[i] is not None:
                letter_boxes[i].config(text=char)

        # Opens the winning screen
        if Gameplay.player_won(hidden_word):
            final_page(True)
            return

        reset_timer()

    else:

        if btn:
            btn.config(bg="gray")

        stage = Gameplay.punish_bob()

        update_bob_images(stage)

        # Opens the losing screen
        if Gameplay.player_lost():
            final_page(False)


def on_button_click(hint_btn, btn_canvas, parent_frame):
    """Reveals one unguessed letter."""

    if game_finished:
        return

    unguessed_letters = [
        char for char in set(current_word)
        if char != " "
        and not Gameplay.already_guessed(
            char,
            guessed_letters
        )
    ]

    # Disables the hint before revealing the letter
    hint_btn.config(
        state=tk.DISABLED,
        bg="gray",
        fg="#333333"
    )

    hint_btn.unbind("<Enter>")
    hint_btn.unbind("<Leave>")

    if unguessed_letters:

        hint_letter = random.choice(
            unguessed_letters
        )

        on_key_press(hint_letter)


def hint_button(parent_frame):
    """Creates the hint and retry buttons."""

    btn_canvas = tk.Canvas(
        parent_frame,
        width=480,
        height=70,
        bg="gray",
        highlightthickness=0
    )

    btn_canvas.place(
        relx=0.5,
        rely=0.94,
        anchor=tk.CENTER
    )

    # Hint button
    hint_btn = tk.Button(
        btn_canvas,
        text="Hint",
        font=("Courier", 20, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        command=lambda: on_button_click(
            hint_btn,
            btn_canvas,
            parent_frame
        )
    )

    btn_canvas.create_window(
        130,
        35,
        window=hint_btn
    )

    hint_btn.bind(
        "<Enter>",
        lambda e: hint_btn.config(
            bg="#8a0303",
            fg="#1a1a1a"
        )
    )

    hint_btn.bind(
        "<Leave>",
        lambda e: hint_btn.config(
            bg="#333333",
            fg="#8a0303"
        )
    )

    # Retry button
    retry_btn = tk.Button(
        btn_canvas,
        text="Retry",
        font=("Courier", 20, "bold"),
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

    btn_canvas.create_window(
        350,
        35,
        window=retry_btn
    )

    retry_btn.bind(
        "<Enter>",
        lambda e: retry_btn.config(
            bg="#8a0303",
            fg="#1a1a1a"
        )
    )

    retry_btn.bind(
        "<Leave>",
        lambda e: retry_btn.config(
            bg="#333333",
            fg="#8a0303"
        )
    )


def create_keyboard(parent_frame):
    """Creates the keyboard and its shading."""

    keyboard_frame = tk.Frame(
        parent_frame,
        bg="gray"
    )

    keyboard_frame.place(
        relx=0.5,
        rely=0.81,
        anchor=tk.CENTER
    )

    rows = [
        ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
        ["Z", "X", "C", "V", "B", "N", "M"]
    ]

    for row_letters in rows:

        row_frame = tk.Frame(
            keyboard_frame,
            bg="gray"
        )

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
                command=lambda l=letter: on_key_press(l)
            )

            btn.pack(
                side=tk.LEFT,
                padx=3
            )

            list_of_buttons[letter] = btn


def create_letter_boxes(parent_frame, word):
    """Creates the letter boxes."""

    global letter_boxes, current_word

    current_word = word.upper()

    letter_boxes.clear()

    word_frame = tk.Frame(
        parent_frame,
        bg=background
    )

    word_frame.place(
        relx=0.5,
        rely=0.67,
        anchor=tk.CENTER
    )

    for i, char in enumerate(current_word):

        if char == " ":

            spacer = tk.Label(
                word_frame,
                text=" ",
                bg=background,
                width=2
            )

            spacer.grid(
                row=0,
                column=i,
                padx=4
            )

            letter_boxes.append(None)

        else:

            box = tk.Label(
                word_frame,
                text="",
                font=("Courier", 28, "bold"),
                width=2,
                height=1,
                bg=key_color,
                fg=font_color,
                relief="ridge",
                bd=4,
                highlightbackground=keyboard_background,
                highlightthickness=2
            )

            box.grid(
                row=0,
                column=i,
                padx=6
            )

            letter_boxes.append(box)


def timer_art(parent_frame):
    """Creates the graphical countdown timer."""

    global timer_canvas, clock_arc, timer_text

    timer_canvas = tk.Canvas(
        parent_frame,
        width=140,
        height=140,
        bg="gray",
        highlightthickness=0
    )

    timer_canvas.place(
        relx=0.82,
        rely=0.36,
        anchor=tk.CENTER
    )

    timer_canvas.create_oval(
        10,
        10,
        130,
        130,
        fill="#333333",
        outline="#8a0303",
        width=4
    )

    clock_arc = timer_canvas.create_arc(
        10,
        10,
        130,
        130,
        start=90,
        extent=359.9,
        fill="#8a0303",
        outline=""
    )

    timer_text = timer_canvas.create_text(
        70,
        70,
        text=str(TOTAL_SECONDS),
        font=("Courier", 28, "bold"),
        fill="white"
    )

    countdown(TOTAL_SECONDS)


def countdown(seconds_left):
    """Updates the timer every second."""

    global timer_id

    timer_id = None

    if game_finished:
        return

    if timer_canvas is None:
        return

    if not timer_canvas.winfo_exists():
        return

    if seconds_left >= 0:

        timer_canvas.itemconfig(
            timer_text,
            text=str(seconds_left)
        )

        extent = (
            seconds_left / TOTAL_SECONDS
        ) * 359.9

        timer_canvas.itemconfig(
            clock_arc,
            extent=extent
        )

        timer_id = root.after(
            1000,
            countdown,
            seconds_left - 1
        )

    else:

        final_page(False)


def reset_timer():
    """Resets the countdown after a correct guess."""

    global timer_id

    if game_finished:
        return

    if timer_id is not None:

        root.after_cancel(timer_id)

        timer_id = None

    countdown(TOTAL_SECONDS)


def final_page(won=False):
    """Records the score and opens the final page."""

    global timer_id, game_finished

    # Prevents the game from ending twice
    if game_finished:
        return

    game_finished = True

    # Stops the countdown
    if timer_id is not None:

        root.after_cancel(timer_id)

        timer_id = None

    # Records the game outcome
    if won:

        Scoring.record_win()

    else:

        player_name = getattr(
            root,
            "player_name",
            ""
        ).strip()

        # Uses the name entered on the welcome page
        # without permanently modifying Scoring.py
        if player_name and hasattr(Scoring, "simpledialog"):

            with patch.object(
                Scoring.simpledialog,
                "askstring",
                return_value=player_name
            ):

                Scoring.record_loss(root)

        else:

            Scoring.record_loss(root)

    # Removes the gameplay graphics
    for widget in root.winfo_children():
        widget.destroy()

    # Opens the final page and supplies the retry function
    FinalPage.create_window_final(
        root,
        won,
        current_word,
        retry_game
    )


if __name__ == "__main__":

    WecomePage.create_window_welcome(
        root,
        create_window_graphics
    )

    root.mainloop()
