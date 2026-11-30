import tkinter as tk

root = tk.Tk()
root.geometry("500x500")

# A Frame forces the background color to render on buggy displays
bg_frame = tk.Frame(root, bg="purple")
bg_frame.pack(fill="both", expand=True)

root.mainloop()