import os
from tkinter import Frame, Label, Button, PhotoImage, X

BG = "#f5f5f5"
ACCENT = "#4f6ef7"
LOGO_FILE = "logo.png"

_logo_img = None


def get_logo():
    global _logo_img
    if _logo_img is not None:
        return _logo_img
    logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), LOGO_FILE)
    if os.path.exists(logo_path):
        try:
            img = PhotoImage(file=logo_path)
            scale = max(1, max(img.width(), img.height()) // 72)
            if scale > 1:
                img = img.subsample(scale, scale)
            _logo_img = img
        except Exception:
            pass
    return _logo_img


def show_header(frame, title):
    bar = Frame(frame, bg="white", highlightbackground="#dddddd", highlightthickness=1)
    bar.pack(fill=X)

    img = get_logo()
    if img:
        logo_lbl = Label(bar, image=img, bg="white")
        logo_lbl.image = img
        logo_lbl.pack(side="left", padx=12, pady=2)
    else:
        Label(bar, text="HHS", font=("Segoe UI", 13, "bold"),
              bg="white", fg=ACCENT).pack(side="left", padx=12, pady=10)

    Label(bar, text=title, font=("Segoe UI", 13, "bold"),
          bg="white", fg="#222222").pack(side="right", padx=12, pady=10)


def primary_button(parent, text, command):
    Button(parent, text=text, font=("Segoe UI", 11, "bold"),
           bg=ACCENT, fg="white", activebackground="#3a56d4",
           activeforeground="white", relief="flat", pady=10, cursor="hand2",
           command=command).pack(fill=X, pady=(0, 8))


def nav_button(parent, text, command):
    Button(parent, text=text, font=("Segoe UI", 11),
           bg="white", fg="#222222", activebackground="#e8eaff",
           relief="solid", bd=1, pady=10, cursor="hand2", anchor="w", padx=16,
           command=command).pack(fill=X, pady=4)


def secondary_button(parent, text, command):
    Button(parent, text=text, font=("Segoe UI", 11),
           bg="white", fg="#222222", activebackground="#e8eaff",
           relief="solid", bd=1, pady=10, cursor="hand2",
           command=command).pack(fill=X, pady=(0, 8))


def logout_button(parent, command):
    Button(parent, text="Logout", font=("Segoe UI", 9),
           bg=BG, fg="#888888", activebackground=BG,
           relief="flat", bd=0, cursor="hand2",
           command=command).pack(pady=(12, 0))


def back_button(parent, command):
    Button(parent, text="Back", font=("Segoe UI", 9),
           bg=BG, fg="#888888", activebackground=BG,
           relief="flat", bd=0, cursor="hand2",
           command=command).pack(pady=(12, 0))
