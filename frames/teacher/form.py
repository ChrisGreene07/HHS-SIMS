import re
from tkinter import Frame, Label, Entry, StringVar, BOTH, X
from tkinter import ttk

import theme

DEPARTMENTS = [
    "Art & Design", "Business Studies", "Computing & IT",
    "Design & Technology", "Drama", "English", "Geography", "History",
    "Languages", "Mathematics", "Media Studies", "Music", "PE & Sport",
    "PSHE", "Religious Studies", "Science", "Sociology",
]


def show(window, teacher, back_to, is_new=False):
    title = "Add Teacher" if is_new else "Edit Teacher"
    window.title(title)
    window.geometry("480x550")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, title)

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    name_var       = StringVar(value=teacher.name       or "")
    department_var = StringVar(value=teacher.department or "")
    email_var      = StringVar(value=teacher.email      or "")

    def field(label_text, var):
        Label(content, text=label_text, font=("Segoe UI", 9),
              bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
        Entry(content, textvariable=var, font=("Segoe UI", 10),
              relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    def combo(label_text, var, values):
        Label(content, text=label_text, font=("Segoe UI", 9),
              bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
        cb = ttk.Combobox(content, textvariable=var, values=values,
                          font=("Segoe UI", 10), state="normal")
        cb.pack(fill=X, pady=(2, 10))
        return cb

    field("Name", name_var)
    combo("Department", department_var, DEPARTMENTS)
    field("Email Address", email_var)

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        back_to(window)

    def save():
        name       = name_var.get().strip()
        department = department_var.get().strip()
        email      = email_var.get().strip()

        if len(name) < 2 or len(name) > 32:
            error_label.config(text="Name must be 2\u201332 characters.")
            return
        if not department:
            error_label.config(text="Please enter a department.")
            return
        if not re.match(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$", email):
            error_label.config(text="Please enter a valid email address.")
            return

        teacher.name = name
        teacher.department = department
        teacher.email = email
        teacher.save()

        frame.pack_forget()
        back_to(window)

    theme.primary_button(content, "Save", save)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
