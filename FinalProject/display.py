#display

import tkinter as tk 

BG_COLOR = "gray"
DRIP_COLOR = "#8a0303"
BUTTON_COLOR = "#333333"

def create_title(parent, text, size=64):
  return tk.Label(
    parent, 
    text=text, 
    font=("Courier", size, "bold"), 
    bg=BG_COLOR,
    fg=DRIP_Color
  )
def creater_button(parent, text, comman):
  btn = tk.Button(
    parent, 
    text=text
    font=("Courier", 24, "bold"),
        bg=BUTTON_COLOR,
        fg=DRIP_COLOR,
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
            bg=DRIP_COLOR,
            fg="#1a1a1a"
        )
    )

    btn.bind(
        "<Leave>",
        lambda e: btn.config(
            bg=BUTTON_COLOR,
            fg=DRIP_COLOR
        )
    )

    return btn
  