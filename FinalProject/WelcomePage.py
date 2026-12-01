# References: Medium
# Welcome page imports
import os
import random
import tkinter as tk
from tkinter import messagebox
from Gameplay import create_gameplay
root = tk.Tk()
root.title("Hangman")


"""sentence, color, and speed settings"""
sentences = ["Hangman"]
type_delay = 150  
drip_color = "#8a0303" 


def animate_drip(canvas, x, start_y, current_y, max_y, radius):
  """single blood drip downward on the canvas."""
  if current_y < max_y:
    next_y = min(current_y + random.uniform(1.5, 3.5), max_y)

    # Draw the vertical streak
    canvas.create_line(
        x,
        current_y,
        x,
        next_y,
        fill=drip_color,
        width=radius * 2,
        capstyle=tk.ROUND,
    )
    # Draw the rounded droplet tip
    canvas.create_oval(
        x - radius,
        next_y - radius,
        x + radius,
        next_y + radius,
        fill=drip_color,
        outline=drip_color,
    )

    # Keep the letters layered on top of the starting point of the drips
    canvas.tag_raise("letter")

    # Schedule next frame of the drip (~30 FPS)
    root.after(30, animate_drip, canvas, x, start_y, next_y, max_y, radius)


def spawn_drips_for_char(canvas, left_x, right_x, bottom_y):
  """Spawns 1 to 2 drips right along the bottom edge of a character."""
  num_drips = random.choice([1, 1, 2])
  for _ in range(num_drips):
    # Keep drips within the letter's horizontal width
    drip_x = random.randint(left_x + 6, right_x - 6)

    # Start right at the bottom edge
    start_y = bottom_y - 5
    max_y = start_y + random.randint(35, 95)
    radius = random.randint(3, 5)

    # Slight random delay before each drip starts falling
    delay = random.randint(50, 300)
    root.after(
        delay,
        animate_drip,
        canvas,
        drip_x,
        start_y,
        start_y,
        max_y,
        radius,
    )


def animate_text(canvas, sentence_idx=0, char_idx=0):
  current_sentence = sentences[sentence_idx]

  if char_idx < len(current_sentence):
    char = current_sentence[char_idx]

    char_spacing = 55
    total_width = len(current_sentence) * char_spacing
    canvas_width = int(canvas["width"])
    start_x = (canvas_width - total_width) // 2 + (char_spacing // 2)

    x = start_x + (char_idx * char_spacing)
    y = 70

    # Draw the individual letter and save its canvas ID
    text_id = canvas.create_text(
        x,
        y,
        text=char,
        fill=drip_color,
        font=("Courier", 72, "bold"),
        tags="letter",
    )

    if char != " ":
      # Get exact bounding box (left, top, right, bottom) of the drawn character
      x1, y1, x2, y2 = canvas.bbox(text_id)
      spawn_drips_for_char(canvas, x1, x2, y2)

    root.after(type_delay, animate_text, canvas, sentence_idx, char_idx + 1)


def create_window_welcome():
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
  button_art(bg_frame)
  exit_button(bg_frame)


def show_rules(parent_frame):
  """show rules here"""
  game_rules = [
      "Rules:",
      "1. Save Bob from his doomed fate by guessing letters.",
      (
          "2. Do not freeze. You will have only 10 seconds to guess the correct"
          " letter or else Bob will be punished."
      ),
      (
          "3. If the correct letter is chosen the entity will be angered and"
          " the letter box will fade."
      ),
      "4. Good luck and may the entity have mercy on us all.",
  ]
  formatted_rules = "\n".join(game_rules)

  # Attach to parent_frame (bg_frame) instead of root
  rules_label = tk.Label(
      parent_frame,
      text=formatted_rules,
      justify="left",
      bg="gray",
      fg="#4A0404",
      font=("Courier", 20, "bold"),
      wraplength=700,
  )
  rules_label.place(relx=0.0, rely=1.0, anchor="sw", x=20, y=-20)


def extra_art(parent_frame):
  """make and place blood splatters here over basic stick figure"""
  script_dir = os.path.dirname(os.path.abspath(__file__))
  img_path = os.path.join(script_dir, "bob.png")

  # Load image using Tkinter 
  img = tk.PhotoImage(file="bob.png")

  
  art_label = tk.Label(parent_frame, image=img, bg="gray", borderwidth=0)

  # Keep a reference to prevent garbage collection
  art_label.image = img
  
def on_button_click(btn, canvas, parent_frame):
  """Plays drip animation when button is clicked."""
  btn.config(state="disabled", bg="#8a0303", fg="black", text="Save Bob.")
  spawn_drips_for_char(canvas, 20, 260, 75)
  root.after(1200, start_game(parent_frame))
def start_game(parent_frame):
    parent_frame.destroy()
    create_gameplay(root)
def button_art(parent_frame):
  """Creates and places the button on the welcome screen."""
  btn_canvas = tk.Canvas(
      parent_frame, width=280, height=180, bg="gray", highlightthickness=0
  )
  btn_canvas.place(relx=0.3, rely=0.50, anchor="center")
  
  #save bob button

  start_btn = tk.Button(
      btn_canvas,
      text="Save Bob.",
      font=("Courier", 24, "bold"),
      bg="#333333",
      fg="#8a0303",
      activebackground="gray",
      activeforeground="white",
      relief="ridge",
      bd=4,
      width=10,
      cursor="hand2",
      command=lambda: on_button_click(start_btn, btn_canvas, parent_frame),
  )
  btn_canvas.create_window(140, 45, window=start_btn)

  start_btn.bind(
      "<Enter>", lambda e: start_btn.config(bg="#8a0303", fg="#1a1a1a")
  )
  start_btn.bind(
      "<Leave>", lambda e: start_btn.config(bg="#333333", fg="#8a0303")
  )

def exit_button(parent_frame):
  """Creates and places an Exit button in the top-right corner."""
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
      command=root.destroy,
  )
  # Place in the top-right corner
  quit_btn.place(relx=0.5, rely=0.50, anchor="center", x=260, y=-45)

  # Hover effects matching your Save Bob button
  quit_btn.bind(
      "<Enter>", lambda e: quit_btn.config(bg="#8a0303", fg="#1a1a1a")
  )
  quit_btn.bind(
      "<Leave>", lambda e: quit_btn.config(bg="#333333", fg="#8a0303")
  )
  
  

def main():
    create_window_welcome()
    root.mainloop()


if __name__ == "__main__":
  main()
