# References: Medium
# Welcome page imports

import os
import random
import tkinter as tk
import Scoring

sentences = ["Hangman"]
type_delay = 150
drip_color = "#8a0303"


def animate_drip(root, canvas, x, start_y, current_y, max_y, radius):
    """Single blood drip downward on the canvas"""

    if not canvas.winfo_exists():
        return

    if current_y < max_y:
        next_y = min(
            current_y + random.uniform(1.5, 3.5),
            max_y
        )

        canvas.create_line(
            x,
            current_y,
            x,
            next_y,
            fill=drip_color,
            width=radius * 2,
            capstyle=tk.ROUND,
        )

        canvas.create_oval(
            x - radius,
            next_y - radius,
            x + radius,
            next_y + radius,
            fill=drip_color,
            outline=drip_color,
        )

        canvas.tag_raise("letter")

        root.after(
            30,
            animate_drip,
            root,
            canvas,
            x,
            start_y,
            next_y,
            max_y,
            radius
        )


def spawn_drips_for_char(root, canvas, left_x, right_x, bottom_y):
    """Spawns 1 to 2 drips along the bottom edge of a character"""

    num_drips = random.choice([1, 1, 2])

    for _ in range(num_drips):
        drip_x = random.randint(left_x + 6, right_x - 6)
        start_y = bottom_y - 5
        max_y = start_y + random.randint(35, 95)
        radius = random.randint(3, 5)

        delay = random.randint(50, 300)

        root.after(
            delay,
            animate_drip,
            root,
            canvas,
            drip_x,
            start_y,
            start_y,
            max_y,
            radius,
        )


def animate_text(root, canvas, sentence_idx=0, char_idx=0):
    """Animates the title one letter at a time"""

    if not canvas.winfo_exists():
        return

    current_sentence = sentences[sentence_idx]

    if char_idx < len(current_sentence):
        char = current_sentence[char_idx]

        char_spacing = 55
        total_width = len(current_sentence) * char_spacing
        canvas_width = int(canvas["width"])

        start_x = (
            (canvas_width - total_width) // 2
            + (char_spacing // 2)
        )

        x = start_x + (char_idx * char_spacing)
        y = 70

        text_id = canvas.create_text(
            x,
            y,
            text=char,
            fill=drip_color,
            font=("Courier", 72, "bold"),
            tags="letter",
        )

        if char != " ":
            x1, y1, x2, y2 = canvas.bbox(text_id)

            spawn_drips_for_char(
                root, canvas, x1, x2, y2
            )

        root.after(
            type_delay,
            animate_text,
            root,
            canvas,
            sentence_idx,
            char_idx + 1
        )


def create_window_welcome(root, start_callback):
    """Builds the welcome screen inside the main game's root window"""

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    root.geometry(f"{screen_width}x{screen_height}")
    root.attributes("-fullscreen", True)

    # Allows the player to exit fullscreen
    root.bind(
        "<Escape>",
        lambda event: root.attributes("-fullscreen", False)
    )

    # Background
    bg_frame = tk.Frame(root, bg="gray")
    bg_frame.pack(fill="both", expand=True)

    # Animated title
    title_canvas = tk.Canvas(
        bg_frame,
        width=800,
        height=260,
        bg="gray",
        highlightthickness=0
    )

    title_canvas.pack(pady=50)

    root.after(
        500,
        animate_text,
        root,
        title_canvas
    )

    show_rules(bg_frame)
    extra_art(bg_frame)

    # Creates the required player name entry
    name_var = name_entry(bg_frame)

    # Creates the start button
    button_art(
        root,
        bg_frame,
        start_callback,
        name_var
    )

    exit_button(root, bg_frame)


def show_rules(parent_frame):
    """Displays the game rules in the bottom-left corner."""
#rules
    game_rules = [
        "Rules:",
        "1. Save Bob from his doomed fate by guessing letters.",
        (
            "2. Do not freeze. You will have only 10 seconds "
            "to guess the correct letter or else Bob will be punished."
        ),
        (
            "3. If the correct letter is chosen the entity will "
            "be angered and the letter box will fade."
        ),
        "4. Good luck and may the entity have mercy on us all.",
    ]

    formatted_rules = "\n".join(game_rules)

    rules_label = tk.Label(
        parent_frame,
        text=formatted_rules,
        justify="left",
        bg="gray",
        fg="#4A0404",
        font=("Courier", 20, "bold"),
        wraplength=700,
    )

    rules_label.place(
        relx=0.0,
        rely=1.0,
        anchor="sw",
        x=20,
        y=-20
    )


def extra_art(parent_frame):
    """Loads Bob's image """

    script_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(script_dir, "Bob.png")

    if os.path.exists(img_path):
        img = tk.PhotoImage(file=img_path)

        art_label = tk.Label(
            parent_frame,
            image=img,
            bg="gray",
            borderwidth=0
        )

        art_label.image = img


def name_entry(parent_frame):
    """Creates a required text box for the player name"""

    name_var = tk.StringVar(master=parent_frame)

    # Instructions above the text box
    name_label = tk.Label(
        parent_frame,
        text="Enter your name to save Bob:",
        font=("Courier", 20, "bold"),
        bg="gray",
        fg="#4A0404"
    )
    #position it 

    name_label.place(
        relx=0.5,
        rely=0.32,
        anchor="center"
    )

    # Player name text box
    name_box = tk.Entry(
        parent_frame,
        textvariable=name_var,
        font=("Courier", 24, "bold"),
        bg="#333333",
        fg="#ff5555",
        insertbackground="#ff5555",
        justify="center",
        relief="ridge",
        bd=4,
        width=20
    )

    name_box.place(
        relx=0.5,
        rely=0.38,
        anchor="center"
    )

    name_box.focus_set()

    return name_var

def on_button_click(
    root, btn, canvas, parent_frame, start_callback, name_var
):
    """Saves the player's name and transitions to gameplay """

    player_name = name_var.get().strip()

    # Requires the player to enter a name
    if not player_name:
        return

    # Stores the player's name for the final page
    root.player_name = player_name

    # Disables the button
    btn.config(
        state="disabled",
        bg="#8a0303",
        fg="black",
        text="Save Bob."
    )

    def launch_game():
        """Removes the welcome page and launches gameplay."""
#opens window
        if parent_frame.winfo_exists():
            parent_frame.destroy()

        start_callback()

    # Schedules the transition before playing the animation
    root.after(1200, launch_game)

    # Plays the blood-drip animation
    spawn_drips_for_char(
        root,
        canvas,
        20,
        260,
        75
    )


    def launch_game():
        """Removes the welcome page and starts gameplay."""

        if parent_frame.winfo_exists():
            parent_frame.destroy()
            start_callback()

    root.after(1200, launch_game)


def button_art(root, parent_frame, start_callback, name_var):
    """Creates the Save Bob button and requires player input."""

    btn_canvas = tk.Canvas(
        parent_frame,
        width=280,
        height=180,
        bg="gray",
        highlightthickness=0
    )

    btn_canvas.place(
        relx=0.3,
        rely=0.50,
        anchor="center"
    )

    # Prevents the game from starting more than once
    game_starting = False

    def start_game():
        nonlocal game_starting

        if not name_var.get().strip() or game_starting:
            return

        game_starting = True

        on_button_click(
            root,
            start_btn,
            btn_canvas,
            parent_frame,
            start_callback,
            name_var
        )

    # Start button
    start_btn = tk.Button(
        btn_canvas,
        text="Save Bob.",
        font=("Courier", 24, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        disabledforeground="#666666",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        state="disabled",
        command=start_game
    )

    btn_canvas.create_window(
        140,
        45,
        window=start_btn
    )

    def check_input(*args):
        """Checks whether the player has entered a name."""

        if game_starting:
            return

        if name_var.get().strip():
            start_btn.config(state="normal")
        else:
            start_btn.config(state="disabled")

    # Detects typing, pasting, and deleting text
    name_var.trace_add("write", check_input)

    def hover_enter(event):
        """Changes the button color when the mouse enters."""

        if start_btn.cget("state") == "normal":
            start_btn.config(
                bg="#8a0303",
                fg="#1a1a1a"
            )

    def hover_leave(event):
        """Restores the original button colors."""

        if not game_starting:
            start_btn.config(
                bg="#333333",
                fg="#8a0303"
            )

    start_btn.bind("<Enter>", hover_enter)
    start_btn.bind("<Leave>", hover_leave)


def exit_button(root, parent_frame):
    """Creates and places the Exit button."""

    quit_btn = tk.Button(
        parent_frame,
        text="Exit",
        font=("Courier", 24, "bold"),
        bg="#333333",
        fg="#8a0303",
        activebackground="gray",
        activeforeground="white",
        relief="ridge",
        bd=4,
        width=10,
        cursor="hand2",
        command=root.destroy
    )

    quit_btn.place(
        relx=0.5,
        rely=0.50,
        anchor="center",
        x=260,
        y=-45
    )

    quit_btn.bind(
        "<Enter>",
        lambda e: quit_btn.config(
            bg="#8a0303",
            fg="#1a1a1a"
        )
    )

    quit_btn.bind(
        "<Leave>",
        lambda e: quit_btn.config(
            bg="#333333",
            fg="#8a0303"
        )
    )


if __name__ == "__main__":
    test_root = tk.Tk()
    test_root.title("Hangman")

    create_window_welcome(
        test_root,
        lambda: print("Welcome page tested!")
    )

    test_root.mainloop()