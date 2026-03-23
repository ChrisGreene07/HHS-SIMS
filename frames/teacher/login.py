from tkinter import Frame, Label, Entry, StringVar, BOTH, X

import theme
import modules.teachers as teachers_module

def show(window):
    window.title("Teacher Login")
    window.geometry("380x400")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Teacher Login")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=24)

    Label(content, text="Please enter your details.",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 16))

    initials_var = StringVar()
    email_var = StringVar()

    Label(content, text="Initials", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=initials_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    Label(content, text="Email Address", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=email_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 16))

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        import frames.main_screen as main_screen
        main_screen.show(window)



    def submit():
        try:
            initials_in = initials_var.get().strip().upper()
        except:
            error_label.config(text="Invalid initials provided.")
            return

        try:
            email_in = email_var.get().strip().lower()
        except:
            error_label.config(text="Invalid email address provided.")
            return

        if not initials_in:
            error_label.config(text="Please enter your initials.")
            return
        if not email_in:
            error_label.config(text="Please enter your email address.")
            return

        all_teachers = teachers_module.get()
        matched = None
        for t in all_teachers:
            email = t.email.strip().lower() if t.email else ""

            if t.id and t.id.upper() == initials_in.upper() and email == email_in.lower():
                matched = t
                break

        if not matched:
            error_label.config(text="No matching teacher found.")
            return

        frame.pack_forget()
        import frames.teacher.home as teacher_home
        teacher_home.show(window, matched)

    theme.primary_button(content, "Submit", submit)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
