#finalPage

import tkinter as tk
import random
import Scoring
# Color and animation settings
bg_color = "gray"
drip_color = "#8a0303"
button_color = "#333333"
type_delay = 150


def animate_drip(canvas, x, current_y, max_y, radius):
    """Animates a single blood drip down the canvas."""
    if not canvas.winfo_exists():
        return

    if current_y < max_y:
        next_y = min(current_y + random.uniform(1.5, 3.5), max_y)

        canvas.create_line(
            x, current_y, x, next_y,
            fill=drip_color,
            width=radius * 2,
            capstyle=tk.ROUND
        )

        canvas.create_oval(
            x - radius,
            next_y - radius,
            x + radius,
            next_y + radius,
            fill=drip_color,
            outline=drip_color
        )

        canvas.tag_raise("letter")

        canvas.after(
            30, animate_drip,
            canvas, x, next_y, max_y, radius
        )


def spawn_drips(canvas, left_x, right_x, bottom_y):
    """Creates random blood drips underneath each letter."""
    num_drips = random.choice([1, 1, 2])

    for _ in range(num_drips):
        drip_x = random.randint(left_x + 6, right_x - 6)
        start_y = bottom_y - 5
        max_y = start_y + random.randint(35, 95)
        radius = random.randint(3, 5)

        canvas.after(
            random.randint(50, 300),
            animate_drip,
            canvas, drip_x, start_y, max_y, radius
        )


def animate_final_text(canvas, sentence, char_idx=0):
    """Types out the final message one letter at a time."""
    if not canvas.winfo_exists():
        return

    if char_idx < len(sentence):
        char = sentence[char_idx]
# Calculate the starting x-position so the title is centered as the letters are typed out 
        char_spacing = 55
        total_width = (len(sentence) - 1)  * char_spacing
        canvas_width = int(canvas["width"])

        start_x = (canvas_width - total_width) // 2
        x = start_x + char_idx * char_spacing + char_spacing // 2

        text_id = canvas.create_text(
            x, 70,
            text=char,
            fill=drip_color,
            font=("Courier", 64, "bold"),
            tags="letter"
        )

        if char != " ":
# The size and the position of the letter so blood drips can generate underneath it 
            x1, y1, x2, y2 = canvas.bbox(text_id)
            spawn_drips(canvas, x1, x2, y2)

        canvas.after(
            type_delay,
            animate_final_text,
            canvas, sentence, char_idx + 1
        )


def draw_bob(parent_frame, won):
    """Draws Bob depending on whether the player won."""
    canvas = tk.Canvas(
        parent_frame,
        width=300,
        height=260,
        bg=bg_color,
        highlightthickness=0
    )

    canvas.pack(pady=5)

    # Bob's head
    canvas.create_oval(
        120, 20, 180, 80,
        outline="#222222",
        width=5
    )

    # Body
    canvas.create_line(150, 80, 150, 160, width=5)

    # Arms
    canvas.create_line(150, 100, 100, 140, width=5)
    canvas.create_line(150, 100, 200, 140, width=5)

    # Legs
    canvas.create_line(150, 160, 110, 220, width=5)
    canvas.create_line(150, 160, 190, 220, width=5)

    if won:
        # Eyes
        canvas.create_oval(134, 38, 140, 44, fill="black")
        canvas.create_oval(160, 38, 166, 44, fill="black")

        # Happy face
        canvas.create_arc(
            135, 43, 165, 67,
            start=180,
            extent=180,
            style=tk.ARC,
            width=3
        )

    else:
        # X-shaped eyes
        for x in [137, 163]:
            canvas.create_line(x-5, 35, x+5, 45, width=3)
            canvas.create_line(x-5, 45, x+5, 35, width=3)

        # Unhappy face
        canvas.create_arc(
            135, 52, 165, 72,
            start=0,
            extent=180,
            style=tk.ARC,
            width=3
        )

        # Decorative blood splatters
        for _ in range(35):
            x = random.randint(85, 215)
            y = random.randint(70, 245)
            radius = random.randint(2, 7)

            canvas.create_oval(
                x-radius, y-radius,
                x+radius, y+radius,
                fill=drip_color,
                outline=""
            )


def create_button(parent_frame, text, command):
    """Creates a button matching the welcome page."""
    btn = tk.Button(
        parent_frame,
        text=text,
        font=("Courier", 24, "bold"),
        bg=button_color,
        fg=drip_color,
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=12,
        cursor="hand2",
        command=command
    )

    btn.bind(
        "<Enter>",
        lambda e: btn.config(
            bg=drip_color,
            fg="#1a1a1a"
        )
    )

    btn.bind(
        "<Leave>",
        lambda e: btn.config(
            bg=button_color,
            fg=drip_color
        )
    )

    return btn


def create_window_final(root, won, secret_word, restart_game=None):
    """Creates the final Hangman screen."""

    root.title("Hangman - The End")
    root.attributes("-fullscreen", True)
#The user can exit the fullscreen mods by pressing Escape
    root.bind(
        "<Escape>",
        lambda event: root.attributes("-fullscreen", False)
    )

    # Background
    bg_frame = tk.Frame(root, bg=bg_color)
    bg_frame.pack(fill="both", expand=True)

    # Determine the outcome (change the title depending) 
    if won:
        title = "Bob Survived."
        message = "You have escaped the entity."
    else:
        title = "Game Over."
        message = "You failed to save Bob."

    # Animated title
    title_canvas = tk.Canvas(
        bg_frame,
        width=850,
        height=230,
        bg=bg_color,
        highlightthickness=0
    )

    title_canvas.pack(pady=(20, 0))

    title_canvas.after(
        500,
        animate_final_text,
        title_canvas,
        title
    )

    # Drawing of Bob
    draw_bob(bg_frame, won)

    # Final message
    message_label = tk.Label(
        bg_frame,
        text=message,
        font=("Courier", 22, "bold"),
        bg=bg_color,
        fg="#4A0404"
    )

    message_label.pack(pady=5)

    # Reveal the correct word
    word_label = tk.Label(
        bg_frame,
        text=f"The word was: {secret_word.upper()}",
        font=("Courier", 20, "bold"),
        bg=bg_color,
        fg="#222222"
    )

    word_label.pack(pady=10)
    # High score leaderboard
    leaderboard_title = tk.Label(
        bg_frame,
        text="TOP 5 WINNING STREAKS",
        font=("Courier", 22, "bold"),
        bg=bg_color,
        fg="#8a0303"
    )

    leaderboard_title.pack(pady=10)

    scores = Scoring.get_top_scores()

    if scores:
        leaderboard_text = ""

        for i, (name, score) in enumerate(scores, start=1):
            leaderboard_text += f"{i}. {name} - {score} wins\n"

    else:
        leaderboard_text = "No high scores yet!"

    leaderboard_label = tk.Label(
        bg_frame,
        text=leaderboard_text,
        font=("Courier", 16, "bold"),
        bg=bg_color,
        fg="#222222",
        justify="center"
    )

    leaderboard_label.pack(pady=5)
    # Button container
    button_frame = tk.Frame(bg_frame, bg=bg_color)
    button_frame.pack(pady=15)

    def play_again():
        """Returns the player to the game."""
        bg_frame.destroy()

        if restart_game is not None:
            restart_game()
        else:
            create_window_final(
                root, True, secret_word
            )

    replay_btn = create_button(
        button_frame,
        "Play Again",
        play_again
    )

    replay_btn.pack(side="left", padx=30)

    quit_btn = create_button(
        button_frame,
        "Exit",
        root.destroy
    )

    quit_btn.pack(side="left", padx=30)

    # Bottom message
    footer = tk.Label(
        bg_frame,
        text="The entity is always watching.",
        font=("Courier", 14, "italic"),
        bg=bg_color,
        fg="#4A0404"
    )

    footer.pack(side="bottom", pady=15)


def main():
    root = tk.Tk()

    # Change True to False to test the losing screen
    create_window_final(root, False, "python")

    root.mainloop()


if __name__ == "__main__":
    main()