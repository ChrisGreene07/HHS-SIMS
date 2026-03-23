import re
from tkinter import Frame, Label, Entry, StringVar, BOTH, X
from tkinter import ttk

import theme

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]
MONTH_TO_NUM = {m: f"{i+1:02d}" for i, m in enumerate(MONTHS)}
NUM_TO_MONTH = {f"{i+1:02d}": m for i, m in enumerate(MONTHS)}


def show(window, student, back_to, is_new=False):
    title = "Add Student" if is_new else "Edit Student"
    window.title(title)
    window.geometry("480x620")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, title)

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    forename_var = StringVar(value=student.forename or "")
    surname_var  = StringVar(value=student.surname  or "")
    gender_var   = StringVar(value=student.gender   or "")
    year_var     = StringVar(value=str(student.year) if student.year else "")

    # Parse existing DOB into day / month-name / year
    dob = student.dob or ""
    dob_parts = dob.split("/") if re.match(r"^\d{2}/\d{2}/\d{4}$", dob) else ["", "", ""]
    dob_day_var   = StringVar(value=dob_parts[0])
    dob_month_var = StringVar(value=NUM_TO_MONTH.get(dob_parts[1], "") if len(dob_parts) > 1 else "")
    dob_year_var  = StringVar(value=dob_parts[2] if len(dob_parts) > 2 else "")

    def field(label_text, var):
        Label(content, text=label_text, font=("Segoe UI", 9),
              bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
        Entry(content, textvariable=var, font=("Segoe UI", 10),
              relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    def combo(label_text, var, values):
        Label(content, text=label_text, font=("Segoe UI", 9),
              bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
        cb = ttk.Combobox(content, textvariable=var, values=values,
                          font=("Segoe UI", 10), state="readonly")
        cb.pack(fill=X, pady=(2, 10))
        return cb

    field("Forename", forename_var)
    field("Surname", surname_var)

    # Date of Birth — three Comboboxes
    Label(content, text="Date of Birth", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    dob_frame = Frame(content, bg=theme.BG)
    dob_frame.pack(fill=X, pady=(2, 10))
    days   = [f"{d:02d}" for d in range(1, 32)]
    dob_years = [str(y) for y in range(2000, 2016)]
    ttk.Combobox(dob_frame, textvariable=dob_day_var, values=days,
                 font=("Segoe UI", 10), state="readonly", width=4).pack(side="left", padx=(0, 4))
    ttk.Combobox(dob_frame, textvariable=dob_month_var, values=MONTHS,
                 font=("Segoe UI", 10), state="readonly", width=11).pack(side="left", padx=(0, 4))
    ttk.Combobox(dob_frame, textvariable=dob_year_var, values=dob_years,
                 font=("Segoe UI", 10), state="readonly", width=6).pack(side="left")

    combo("Gender", gender_var, ["Male", "Female", "Other", "Prefer not to say"])
    combo("Year Group", year_var, [str(y) for y in range(7, 14)])

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(0, 8))

    def cancel():
        frame.pack_forget()
        back_to(window)

    def save():
        forename  = forename_var.get().strip()
        surname   = surname_var.get().strip().upper()
        day       = dob_day_var.get().strip()
        month_name = dob_month_var.get().strip()
        dob_year  = dob_year_var.get().strip()
        gender    = gender_var.get().strip()
        year      = year_var.get().strip()

        if len(forename) < 2 or len(forename) > 32:
            error_label.config(text="Forename must be 2\u201332 characters.")
            return
        if len(surname) < 2 or len(surname) > 32:
            error_label.config(text="Surname must be 2\u201332 characters.")
            return
        if not day or not month_name or not dob_year:
            error_label.config(text="Please select a date of birth.")
            return
        if not gender:
            error_label.config(text="Please select a gender.")
            return
        if not year:
            error_label.config(text="Please select a year group.")
            return

        dob = f"{day}/{MONTH_TO_NUM[month_name]}/{dob_year}"

        student.forename = forename
        student.surname  = surname
        student.dob      = dob
        student.gender   = gender
        student.year     = year
        student.save()

        frame.pack_forget()
        back_to(window)

    theme.primary_button(content, "Save", save)
    theme.secondary_button(content, "Cancel", cancel)

    frame.pack(fill=BOTH, expand=True)
    return frame
