
import tkinter as tk
import random
import Scoring

# Color and animation settings
bg_color = "gray"
drip_color = "#8a0303"
button_color = "#333333"
type_delay = 150


def animate_drip(canvas, x, current_y, max_y, radius):
    """Animates a single blood drip"""

    if not canvas.winfo_exists():
        return

    if current_y < max_y:
        next_y = min(
            current_y + random.uniform(1.5, 3.5),
            max_y
        )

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
            30,
            animate_drip,
            canvas, x, next_y, max_y, radius
        )


def spawn_drips(canvas, left_x, right_x, bottom_y):
    """Creates random blood drips underneath each letter"""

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
    """Types out the final message like typewriter """

    if not canvas.winfo_exists():
        return

    if char_idx < len(sentence):
        char = sentence[char_idx]

        char_spacing = 55
        total_width = len(sentence) * char_spacing
        canvas_width = int(canvas["width"])

        start_x = (canvas_width - total_width) // 2

        x = (
            start_x
            + char_idx * char_spacing
            + char_spacing // 2
        )

        text_id = canvas.create_text(
            x, 70,
            text=char,
            fill=drip_color,
            font=("Courier", 64, "bold"),
            tags="letter"
        )

        if char != " ":
            x1, y1, x2, y2 = canvas.bbox(text_id)
            spawn_drips(canvas, x1, x2, y2)

        canvas.after(
            type_delay,
            animate_final_text,
            canvas, sentence, char_idx + 1
        )


def draw_bob(parent_frame, won):
    """Draws Bob depending on whether the player won or lost"""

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
    canvas.create_line(
        150, 80, 150, 160,
        width=5
    )

    # Arms
    canvas.create_line(
        150, 100, 100, 140,
        width=5
    )

    canvas.create_line(
        150, 100, 200, 140,
        width=5
    )

    # Legs
    canvas.create_line(
        150, 160, 110, 220,
        width=5
    )

    canvas.create_line(
        150, 160, 190, 220,
        width=5
    )

    if won:

        # Eyes
        canvas.create_oval(
            134, 38, 140, 44,
            fill="black"
        )

        canvas.create_oval(
            160, 38, 166, 44,
            fill="black"
        )

        # Happy face
        canvas.create_arc(
            135, 43, 165, 67,
            start=180,
            extent=180,
            style=tk.ARC,
            width=3
        )

    else:

        # X eyes
        for x in [137, 163]:
            canvas.create_line(
                x - 5, 35, x + 5, 45,
                width=3
            )

            canvas.create_line(
                x - 5, 45, x + 5, 35,
                width=3
            )

        # Unhappy face :(
        canvas.create_arc(
            135, 52, 165, 72,
            start=0,
            extent=180,
            style=tk.ARC,
            width=3
        )

        # blood splatters
        for _ in range(35):
            x = random.randint(85, 215)
            y = random.randint(70, 245)
            radius = random.randint(2, 7)

            canvas.create_oval(
                x - radius,
                y - radius,
                x + radius,
                y + radius,
                fill=drip_color,
                outline=""
            )


def create_button(parent_frame, text, command):
    """Creates a button matching the welcome page """
#button building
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
#bind button for retry
    btn.bind(
        "<Enter>",
        lambda e: btn.config(
            bg=drip_color,
            fg="#1a1a1a"
        )
    )
#bind button for exit
    btn.bind(
        "<Leave>",
        lambda e: btn.config(
            bg=button_color,
            fg=drip_color
        )
    )
#return what button was pressed
    return btn


def show_leaderboard(parent_frame):
    """Displays saved scores and the current streak"""

    root = parent_frame.winfo_toplevel()

    player_name = getattr(root, "player_name", "Guest")
    scores = Scoring.load_scores()
    current_streak = Scoring.current_streak

    # Includes the active winning streak
    if current_streak > 0:
        scores.append((player_name, current_streak))

    scores.sort(key=lambda x: x[1], reverse=True)
    scores = scores[:5]

    leaderboard_frame = tk.Frame(
        parent_frame,
        bg=button_color,
        highlightbackground=drip_color,
        highlightthickness=3,
        padx=15,
        pady=10
    )

    leaderboard_frame.pack(
        side="right",
        padx=30,
        pady=5
    )

    leaderboard_title = tk.Label(
        leaderboard_frame,
        text="LEADERBOARD",
        font=("Courier", 24, "bold"),
        bg=button_color,
        fg="#ff5555"
    )

    leaderboard_title.pack(pady=3)

    subtitle = tk.Label(
        leaderboard_frame,
        text="TOP 5 WINNING STREAKS",
        font=("Courier", 14, "bold"),
        bg=button_color,
        fg="white"
    )

    subtitle.pack(pady=(0, 8))

    # Displays only five leaderboard positions
    for i in range(5):

        if i < len(scores):
            name, score = scores[i]

            if score == 1:
                score_text = f"{i + 1}. {name} - {score} win"
            else:
                score_text = f"{i + 1}. {name} - {score} wins"

            if name == player_name:
                text_color = "#ff5555"
            else:
                text_color = "white"

        else:
            score_text = f"{i + 1}. ---"
            text_color = "#888888"

        score_label = tk.Label(
            leaderboard_frame,
            text=score_text,
            font=("Courier", 16, "bold"),
            bg=button_color,
            fg=text_color,
            anchor="w",
            justify="left",
            wraplength=350
        )

        score_label.pack(fill="x", pady=3)

    # Decorative divider
    divider = tk.Frame(
        leaderboard_frame,
        bg=drip_color,
        height=2
    )

    divider.pack(fill="x", pady=8)

    # Displays the player's name
    player_label = tk.Label(
        leaderboard_frame,
        text=f"Player: {player_name}",
        font=("Courier", 16, "bold"),
        bg=button_color,
        fg="#ff5555",
        wraplength=350
    )

    player_label.pack(pady=3)

    # Displays the current winning streak
    streak_label = tk.Label(
        leaderboard_frame,
        text=f"Current streak: {current_streak}",
        font=("Courier", 16, "bold"),
        bg=button_color,
        fg="white"
    )

    streak_label.pack(pady=3)


def create_window_final(root, won, secret_word, restart_game=None):
    """Creates the final Hangman screen."""

    root.title("Hangman - The End")
    root.attributes("-fullscreen", True)

    root.bind(
        "<Escape>",
        lambda event: root.attributes("-fullscreen", False)
    )

    # Background
    bg_frame = tk.Frame(
        root,
        bg=bg_color
    )

    bg_frame.pack(fill="both", expand=True)

    # Determines the outcome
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
        height=200,
        bg=bg_color,
        highlightthickness=0
    )

    title_canvas.pack(pady=(10, 0))

    title_canvas.after(
        500,
        animate_final_text,
        title_canvas,
        title
    )

    # Container for Bob and the leaderboard
    content_frame = tk.Frame(
        bg_frame,
        bg=bg_color
    )

    content_frame.pack(fill="x", padx=30)

    # Bob's side of the screen
    bob_frame = tk.Frame(
        content_frame,
        bg=bg_color
    )

    bob_frame.pack(
        side="left",
        fill="both",
        expand=True
    )

    draw_bob(bob_frame, won)

    # Final message
    message_label = tk.Label(
        bob_frame,
        text=message,
        font=("Courier", 22, "bold"),
        bg=bg_color,
        fg="#4A0404",
        wraplength=500
    )

    message_label.pack(pady=5)

    # Reveals the correct word
    word_label = tk.Label(
        bob_frame,
        text=f"The word was: {secret_word.upper()}",
        font=("Courier", 20, "bold"),
        bg=bg_color,
        fg="#222222",
        wraplength=500
    )

    word_label.pack(pady=10)

    # Leaderboard
    show_leaderboard(content_frame)

    # Button container
    button_frame = tk.Frame(
        bg_frame,
        bg=bg_color
    )

    button_frame.place(
        relx=0.5,
        rely=0.85,
        anchor="center"
    )

    def play_again():
        """Returns the player to gameplay."""

        if callable(restart_game):
            restart_game()

    # Play Again button
    replay_btn = create_button(
        button_frame,
        "Play Again",
        play_again
    )

    replay_btn.pack(
        side="left",
        padx=30
    )

    if not callable(restart_game):
        replay_btn.config(state=tk.DISABLED)

    # Exit button
    quit_btn = create_button(
        button_frame,
        "Exit",
        root.destroy
    )

    quit_btn.pack(
        side="left",
        padx=30
    )

    button_frame.lift()

    # Bottom message
    footer = tk.Label(
        bg_frame,
        text="The entity is always watching.",
        font=("Courier", 14, "italic"),
        bg=bg_color,
        fg="#4A0404"
    )

    footer.place(
        relx=0.5,
        rely=1.0,
        anchor="s",
        y=-15
    )

    footer.lift()


def main():
    """Tests the final page"""

    root = tk.Tk()
    root.player_name = "Test Player"

    create_window_final(root, False, "python")

    root.mainloop()


if __name__ == "__main__":
    main()
