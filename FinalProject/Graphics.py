#graphics

import os
import random
import tkinter as tk
from tkinter import messagebox
import tkinter.font as tkf
import FinalPage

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
TOTAL_SECONDS = 10
timer_canvas = None
clock_arc = None
timer_text = None
timer_id = None  # Tracks the active countdown loop so it can be canceled

# Bob image frames & canvas globals
art_canvas = None
bob_canvas_img = None
wrong_guesses = 0

# Pair each image with its (x_offset, y_offset) in pixels from the canvas center.
# Adjust these numbers (+x = right, -x = left, +y = down, -y = up) until Bob stays completely still.
bob_frames = [
    ("Bob.png", 0, 0),
    ("Bob_left_arm_missing.png", 0, 0),
    ("botharms_leftleg_missing.png",0, 0),
    ("section 2(8).png", 0, 0),
    ("everything_missing.png", 0, 0),
]
loaded_bob_images = []
BOB_BOX_WIDTH = 400
BOB_BOX_HEIGHT = 400

"""creates window"""
def create_window_graphics():
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.geometry(f"{screen_width}x{screen_height}")
    root.attributes("-fullscreen", True)
    root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))

  bg_frame = tk.Frame(root, bg="gray")
  bg_frame.pack(fill="both", expand=True)

  # Expanded width and height so the size 72 title and long drips aren't clipped
  title_canvas = tk.Canvas(
      bg_frame, width=800, height=260, bg="gray", highlightthickness=0
  )
  title_canvas.pack(pady=50)

  # Wait 500ms for the fullscreen window to load, then start typing
  root.after(500, animate_text, title_canvas)

  # Pass bg_frame into show_rules and extra_art so both sit ON TOP of the gray frame
  show_rules(bg_frame)

def preload_images():
    """Loads all Bob images and sizes the canvas to fit the largest frame without clipping."""
    global BOB_BOX_WIDTH, BOB_BOX_HEIGHT
    loaded_bob_images.clear()
    script_dir = os.path.dirname(os.path.abspath(__file__))

    max_w, max_h = 0, 0
    for filename, _, _ in bob_frames:
        img_path = os.path.join(script_dir, filename)
        img = tk.PhotoImage(file=img_path)
        loaded_bob_images.append(img)
        max_w = max(max_w, img.width())
        max_h = max(max_h, img.height())

    # Add a small buffer so the top of his head never clips
    BOB_BOX_WIDTH = max_w + 20
    BOB_BOX_HEIGHT = max_h + 20


def create_window_graphics():
    """Creates window where the game is played."""
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.geometry(f"{screen_width}x{screen_height}")
    root.attributes("-fullscreen", True)
    root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))

    preload_images()

    bg_frame = tk.Frame(root, bg="gray")
    bg_frame.pack(fill="both", expand=True)

    # Reduced height & padding so title_canvas doesn't overlap the top of Bob's head
    title_canvas = tk.Canvas(
        bg_frame, width=800, height=140, bg="gray", highlightthickness=0
    )
    title_canvas.pack(pady=15)

    extra_art(bg_frame)
    create_letter_boxes(bg_frame, "HANGMAN")
    create_keyboard(bg_frame)
    timer_art(bg_frame)
    hint_button(bg_frame)

def update_bob_images(stage):
    """Updates Bob's image and moves it by its exact pixel offset so his head stays locked."""
    if stage < len(loaded_bob_images):
        _, offset_x, offset_y = bob_frames[stage]
        art_canvas.itemconfig(bob_canvas_img, image=loaded_bob_images[stage])
        art_canvas.coords(
            bob_canvas_img,
            (BOB_BOX_WIDTH // 2) + offset_x,
            (BOB_BOX_HEIGHT // 2) + offset_y,
        )


def extra_art(parent_frame):
    """Places Bob inside an auto-sized canvas below the title. With a box around him"""
    global art_canvas, bob_canvas_img
    art_canvas = tk.Canvas(
        parent_frame,
        width=BOB_BOX_WIDTH,
        height=BOB_BOX_HEIGHT,
        bg="dark gray",
        highlightbackground="#8a0303",
        highlightthickness=5,
    )
    art_canvas.place(relx=0.5, rely=0.36, anchor=tk.CENTER)

    bob_canvas_img = art_canvas.create_image(
        BOB_BOX_WIDTH // 2,
        BOB_BOX_HEIGHT // 2,
        anchor=tk.CENTER,
    )
    update_bob_images(0)


def on_key_press(letter):
    """Handles letter guesses and updates Bob on wrong guesses."""
    global wrong_guesses
    btn = list_of_buttons.get(letter)
    if btn:
        btn.config(state=tk.DISABLED)

    if letter in current_word:
        if btn:
            btn.config(bg=correct_guess_key)
        for i, char in enumerate(current_word):
            if char == letter and letter_boxes[i] is not None:
                letter_boxes[i].config(text=letter)
        reset_timer()
    else:
        if btn:
            btn.config(bg="gray")
        # Increment wrong guesses and change Bob's image
        wrong_guesses += 1
        update_bob_images(wrong_guesses)

        # Trigger game over on the final image
        if wrong_guesses >= len(bob_frames) - 1:
            messagebox.showinfo("Game Over", "You ran out of guesses!")


def on_button_click(*args):
    pass


def hint_button(parent_frame):
    btn_canvas = tk.Canvas(
        parent_frame,
        width=280,
        height=70,
        bg="gray",
        highlightthickness=0,
    )
    btn_canvas.place(relx=0.5, rely=0.94, anchor=tk.CENTER)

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
        command=lambda: on_button_click(hint_btn, btn_canvas, parent_frame),
    )
    btn_canvas.create_window(140, 35, window=hint_btn)

    hint_btn.bind("<Enter>", lambda e: hint_btn.config(bg="#8a0303", fg="#1a1a1a"))
    hint_btn.bind("<Leave>", lambda e: hint_btn.config(bg="#333333", fg="#8a0303"))


def create_letter_boxes(parent_frame, word):
    """Creates themed letter boxes below the center image."""
    global letter_boxes, current_word
    current_word = word.upper()
    letter_boxes.clear()

    word_frame = tk.Frame(parent_frame, bg=background)
    word_frame.place(relx=0.5, rely=0.67, anchor=tk.CENTER)

    for i, char in enumerate(current_word):
        if char == " ":
            spacer = tk.Label(word_frame, text=" ", bg=background, width=2)
            spacer.grid(row=0, column=i, padx=4)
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
                highlightthickness=2,
            )
            box.grid(row=0, column=i, padx=6)
            letter_boxes.append(box)


def create_keyboard(parent_frame):
    keyboard_frame = tk.Frame(parent_frame, bg="gray")
    keyboard_frame.place(relx=0.5, rely=0.81, anchor=tk.CENTER)

    rows = [
        ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
        ["Z", "X", "C", "V", "B", "N", "M"],
    ]

    for row_index, row_letters in enumerate(rows):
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
                command=lambda l=letter: on_key_press(l),
            )
            btn.pack(side=tk.LEFT, padx=3)
            list_of_buttons[letter] = btn


def reset_timer():
    """Cancels the current countdown and restarts from TOTAL_SECONDS."""
    global timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None
    countdown(TOTAL_SECONDS)


def final_page():
    """Runs when the timer reaches 0."""
    messagebox.showinfo("Time's Up!", "You ran out of time!")


def timer_art(parent_frame):
    """Creates and starts the circular countdown timer in the top-right corner."""
    global timer_canvas, clock_arc, timer_text
    canvas_size = 130
    timer_canvas = tk.Canvas(
        parent_frame,
        width=canvas_size,
        height=canvas_size,
        bg="gray",
        highlightthickness=0,
    )
    timer_canvas.place(relx=0.90, rely=0.12, anchor=tk.CENTER)

    # Background ring
    timer_canvas.create_oval(
        15, 15, canvas_size - 15, canvas_size - 15, outline="#333333", width=8
    )

    # Shrinking progress arc (starts at 12 o'clock)
    clock_arc = timer_canvas.create_arc(
        15,
        15,
        canvas_size - 15,
        canvas_size - 15,
        start=90,
        extent=-359.9,
        outline="#8a0303",
        width=8,
        style=tk.ARC,
    )

    # Center countdown text
    timer_text = timer_canvas.create_text(
        canvas_size / 2,
        canvas_size / 2,
        text=f"{TOTAL_SECONDS}s",
        font=("Courier", 20, "bold"),
        fill="black",
    )

    # Start the initial countdown
    reset_timer()


def countdown(seconds_left):
    global timer_id
    if seconds_left > 0:
        timer_canvas.itemconfig(timer_text, text=f"{seconds_left}s")
        angle = -359.9 * (seconds_left / TOTAL_SECONDS)
        timer_canvas.itemconfig(clock_arc, extent=angle)
        timer_id = root.after(1000, countdown, seconds_left - 1)
    else:
        timer_id = None
        timer_canvas.itemconfig(timer_text, text="0s")
        timer_canvas.itemconfig(clock_arc, extent=0)
        final_page()


def main():
    create_window_graphics()
    root.mainloop()


if __name__ == "__main__":
    main()
  extra_art(bg_frame)
