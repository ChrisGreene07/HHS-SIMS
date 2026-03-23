from tkinter import Frame, Label, Entry, StringVar, BOTH, X

import theme
import modules.classes as classes_module


def show(window, cls, back_to):
    is_new = cls is None
    title = "Add Class" if is_new else "Edit Class"
    window.title(title)
    window.geometry("480x380")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, title)

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    code_var = StringVar(value=cls['class_id'] if cls else "")
    name_var = StringVar(value=cls['subject']   if cls else "")

    code_entry = Entry(content, textvariable=code_var, font=("Segoe UI", 10),
                       relief="solid", bd=1)
    Label(content, text="Class Code", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    code_entry.pack(fill=X, pady=(2, 10))
    if not is_new:
        code_entry.config(state="disabled")

    Label(content, text="Class Name", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=name_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 16))

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        back_to(window)

    def save():
        code = code_var.get().strip()
        name = name_var.get().strip()
        if not code:
            error_label.config(text="Please enter a class code.")
            return
        if not name:
            error_label.config(text="Please enter a class name.")
            return
        classes_module.save_class(code, name)
        frame.pack_forget()
        back_to(window)

    theme.primary_button(content, "Save", save)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
