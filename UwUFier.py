import ctypes
import tkinter as tk
from tkinter import ttk
# pleaser don't jerk off to this code

# make it sexy like Win11
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

# my very hot function to uwu-fy you and make you
def uwu_fier():
    txt = entry.get()
    uwutxt = (
        txt.replace("r", "w").replace("l", "w").replace("R", "W").replace("L", "W")
    )
    output_label.config(text=uwutxt if uwutxt else "Type something to UwU-fy!")

def copy_text():
    text = output_label.cget("text")
    if text and text not in ("Your UwU text will show herre...", "Type something to UwU-fy!"):
        app.clipboard_clear()
        app.clipboard_append(text)
        copy_button.config(text="Copied! ✨")
        app.after(1500, lambda: copy_button.config(text="Copy"))

# app's setup
app = tk.Tk()
app.geometry("420x330")
app.title("UwUfier")
app.configure(bg="#1e1e2e")
app.resizable(False, False)

# the style of it
style = ttk.Style()
style.theme_use("clam")
style.configure("Card.TFrame", background="#1e1e2e")
style.configure(
    "Title.TLabel",
    background="#1e1e2e",
    foreground="#f5c2e7",
    font=("Segoe UI", 16, "bold")
)
style.configure(
    "Result.TLabel",
    background="#2a2b3c",
    foreground="#cdd6f4",
    font=("Segoe UI", 11),
    padding=12,
    anchor="center"
)
style.configure(
    "Accent.TButton",
    background="#f5c2e7",
    foreground="#1e1e2e",
    font=("Segoe UI", 10, "bold"),
    borderwidth=0,
    padding=(20, 8)
)
style.map(
    "Accent.TButton",
    background=[("active", "#eba0ac"), ("pressed", "#f38ba8")]
)

# secondary style for the la' copy buttón
style.configure(
    "Secondary.TButton",
    background="#313244",
    foreground="#cdd6f4",
    font=("Segoe UI", 10, "bold"),
    borderwidth=0,
    padding=(16, 8)
)
style.map(
    "Secondary.TButton",
    background=[("active", "#45475a"), ("pressed", "#585b70")]
)

# me thinks layout 
container = ttk.Frame(app, style="Card.TFrame", padding=25)
container.pack(fill="both", expand=True)
ttk.Label(container, text="UwUfier ✨", style="Title.TLabel").pack(pady=(0, 15))
entry = tk.Entry(
    container,
    font=("Segoe UI", 11),
    bg="#2a2b3c",
    fg="#cdd6f4",
    insertbackground="#f5c2e7",
    relief="flat",
    justify="center"
)
entry.pack(fill="x", ipady=8, pady=(0, 12))
entry.focus()
app.bind("<Return>", lambda event: uwu_fier())

# hold both of my sexy buttons next to each other, so they can get all close and snugly
btn_frame = ttk.Frame(container, style="Card.TFrame")
btn_frame.pack(pady=(0, 16))


button = ttk.Button(
    btn_frame,
    text="UwUfy",
    style="Accent.TButton",
    command=uwu_fier,
    cursor="hand2"
)
button.pack(side="left", padx=(0, 8))

#sweet subtle copy button for some reason i guees i forgot the reason
copy_button = ttk.Button(
    btn_frame,
    text="Copy",
    style="Secondary.TButton",
    command=copy_text,
    cursor="hand2"
)
copy_button.pack(side="left")

output_label = ttk.Label(
    container,
    text="Your UwU text will show herre...",
    style="Result.TLabel",
    wraplength=340
)

# look at my sexy output label!
output_label.pack(fill="x")
app.mainloop()