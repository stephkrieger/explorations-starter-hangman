#main

import tkinter as tk
import WelcomePage
import Gameplay

root = tk.Tk()
root.title("Hangman")


def start_game():
    """Switches from welcome page to gameplay."""

    #Remove everything from the welcome page
    for widget in root.winfo_children():
        widget.destroy()

    #Open gameplay
    Gameplay.create_gameplay(root,start_game)


def start_welcome():
    """Opens the welcome page."""
    WelcomePage.create_window_welcome(root, start_game)


def main():
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    root.geometry(f"{screen_width}x{screen_height}")
    root.attributes("-fullscreen", True)

    #Allow Escape to exit fullscreen
    root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))

    start_welcome()

    root.mainloop()


if __name__ == "__main__":
    main()
