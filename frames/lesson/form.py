import json
import os
from tkinter import Frame, Label, Entry, StringVar, BOTH, X
from tkinter import ttk

import theme


def _load_rooms():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "rooms.txt")
    try:
        with open(path, "r") as f:
            data = json.load(f)
        return sorted(r["room_id"] for r in data if r.get("room_id"))
    except Exception:
        return []


def show(window, lesson, cls, back_to):
    is_new = lesson is None
    title = "Add Lesson" if is_new else "Edit Lesson"
    window.title(title)
    window.geometry("480x480")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, title)

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    label_var = StringVar()
    room_var  = StringVar(value=(lesson.room if lesson and lesson.room else ""))

    Label(content, text="Lesson Label", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=label_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    Label(content, text="Room", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    ttk.Combobox(content, textvariable=room_var, values=_load_rooms(),
                 font=("Segoe UI", 10), state="normal").pack(fill=X, pady=(2, 16))

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        back_to(window)

    def save():
        if not label_var.get().strip():
            error_label.config(text="Please enter a lesson label.")
            return
        frame.pack_forget()
        back_to(window)

    theme.primary_button(content, "Save", save)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
