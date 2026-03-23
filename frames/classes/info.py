from tkinter import Frame, Label, Listbox, Scrollbar, BOTH, X, Y, LEFT, RIGHT

import theme
import modules.classes as classes_module
import modules.students as students_module


PERIOD_DISPLAY = {
    "Reg": "Registration",
    "1": "Period 1", "2": "Period 2", "3": "Period 3",
    "4": "Period 4", "5": "Period 5"
}
DAY_DISPLAY = {
    "Mon": "Monday", "Tue": "Tuesday", "Wed": "Wednesday",
    "Thu": "Thursday", "Fri": "Friday"
}


def show(window, class_id, user, back_to, week=None, day=None, period=None):
    result = classes_module.get(id=class_id)
    window.title(f"Class Info - {class_id}")
    window.geometry("540x480")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Class Information")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=32, pady=16)

    if result:
        class_data, students_list = result
        subject = class_data.get("subject", class_id)
    else:
        class_data, students_list = None, []
        subject = class_id

    Label(content, text=subject, font=("Segoe UI", 13, "bold"),
          bg=theme.BG, fg="#222222").pack(anchor="w", pady=(0, 4))
    Label(content, text=f"Class ID: {class_id}", font=("Segoe UI", 9),
          bg=theme.BG, fg="#777777").pack(anchor="w", pady=(0, 4))

    if week is not None and day is not None and period is not None:
        loc_text = f"Week {week}  \u2022  {DAY_DISPLAY.get(day, day)}  \u2022  {PERIOD_DISPLAY.get(period, period)}"
        Label(content, text=loc_text, font=("Segoe UI", 9, "italic"),
              bg=theme.BG, fg=theme.ACCENT).pack(anchor="w", pady=(0, 12))

    Label(content, text="Students in this class:", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444").pack(anchor="w", pady=(4, 4))

    list_frame = Frame(content, bg=theme.BG)
    list_frame.pack(fill=BOTH, expand=True)

    scrollbar = Scrollbar(list_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox = Listbox(list_frame, font=("Segoe UI", 10), relief="solid", bd=1,
                      yscrollcommand=scrollbar.set, activestyle="none",
                      selectbackground=theme.ACCENT, selectforeground="white")
    listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=listbox.yview)

    for student in students_list:
        name = f"{student.get('surname', '')} {student.get('forename', '')} ({student.get('studentId', '')})"
        listbox.insert("end", name)

    def on_student_double_click(event):
        if not listbox.curselection():
            return
        value = listbox.get(listbox.curselection()[0])
        student_id = value.split("(")[-1].rstrip(")")
        try:
            student_id = int(student_id)
        except ValueError:
            pass
        student = students_module.get(id=student_id)
        if student:
            frame.pack_forget()
            import frames.student.info as student_info
            student_info.show(window, student, lambda w: show(w, class_id, user, back_to, week, day, period), logged_in_user=user)

    listbox.bind("<Double-Button-1>", on_student_double_click)

    def go_back():
        frame.pack_forget()
        back_to(window)

    theme.back_button(content, go_back)

    frame.pack(fill=BOTH, expand=True)
    return frame
