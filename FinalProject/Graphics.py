#graphics
import os
import random
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Hangman")

"""color settings"""

bob_background = "432C16"
background = "gray"
keyboard_background = "#8a0303"
correct_guess_key = "gray"
key_color = "#D2B48C"
font_color = "black"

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
  extra_art(bg_frame)
