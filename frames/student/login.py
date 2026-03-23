from tkinter import Frame, Label, Entry, StringVar, messagebox, BOTH, X
from tkinter import ttk

import theme
import modules.students as students_module

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]
MONTH_TO_NUM = {m: f"{i+1:02d}" for i, m in enumerate(MONTHS)}


def show(window):
    window.title("Student Login")
    window.geometry("380x460")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Student Login")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=24)

    Label(content, text="Please enter your details.",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 16))

    forename_var  = StringVar()
    surname_var   = StringVar()
    dob_day_var   = StringVar()
    dob_month_var = StringVar()
    dob_year_var  = StringVar()

    Label(content, text="Forename", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=forename_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    Label(content, text="Surname", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=surname_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    Label(content, text="Date of Birth", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    dob_frame = Frame(content, bg=theme.BG)
    dob_frame.pack(fill=X, pady=(2, 16))
    days      = [f"{d:02d}" for d in range(1, 32)]
    dob_years = [str(y) for y in range(2000, 2016)]
    ttk.Combobox(dob_frame, textvariable=dob_day_var, values=days,
                 font=("Segoe UI", 10), state="readonly", width=4).pack(side="left", padx=(0, 4))
    ttk.Combobox(dob_frame, textvariable=dob_month_var, values=MONTHS,
                 font=("Segoe UI", 10), state="readonly", width=11).pack(side="left", padx=(0, 4))
    ttk.Combobox(dob_frame, textvariable=dob_year_var, values=dob_years,
                 font=("Segoe UI", 10), state="readonly", width=6).pack(side="left")

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        import frames.main_screen as main_screen
        main_screen.show(window)

    def submit():
        fn  = forename_var.get().strip().lower()
        sn  = surname_var.get().strip().upper()
        day = dob_day_var.get().strip()
        mon = dob_month_var.get().strip()
        yr  = dob_year_var.get().strip()
        dob = f"{day}/{MONTH_TO_NUM[mon]}/{yr}" if (day and mon and yr) else ""

        if not fn:
            error_label.config(text="Please enter your forename.")
            return
        if not sn:
            error_label.config(text="Please enter your surname.")
            return
        if not dob:
            error_label.config(text="Please select your date of birth.")
            return

        all_students = students_module.get()
        matched = None
        for s in all_students:
            s_fn = s.forename.strip().lower()
            s_sn = s.surname.strip().upper()
            s_dob = s.dob.strip()
            if s_fn == fn and s_sn == sn and s_dob == dob:
                matched = s
                break

        if not matched:
            error_label.config(text="No matching student found.")
            return

        frame.pack_forget()
        import frames.student.home as student_home
        student_home.show(window, matched)

    theme.primary_button(content, "Submit", submit)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
