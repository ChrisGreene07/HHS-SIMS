from tkinter import Frame, Label, messagebox, BOTH, X

import theme


def show(window, teacher, back_to, logged_in_user=None):
    window.title("Teacher Information")
    window.geometry("480x480")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Teacher Information")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    Label(content, text=teacher.get_display_name(),
          font=("Segoe UI", 12, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 16))

    fields = [
        ("Name",       teacher.name),
        ("Department", teacher.department),
        ("Email",      teacher.email),
    ]

    info_frame = Frame(content, bg=theme.BG)
    info_frame.pack(fill=X, pady=(0, 16))

    for label_text, value in fields:
        row = Frame(info_frame, bg=theme.BG)
        row.pack(fill=X, pady=2)
        Label(row, text=f"{label_text}:", font=("Segoe UI", 9),
              bg=theme.BG, fg="#777777", width=14, anchor="w").pack(side="left")
        Label(row, text=value, font=("Segoe UI", 9),
              bg=theme.BG, fg="#222222", anchor="w").pack(side="left")

    def go_edit():
        frame.pack_forget()
        import frames.teacher.form as teacher_form
        teacher_form.show(window, teacher, lambda w: show(w, teacher, back_to, logged_in_user), is_new=False)

    def go_timetable():
        frame.pack_forget()
        import frames.timetable.timetable as timetable
        timetable.show(window, teacher, lambda w: show(w, teacher, back_to, logged_in_user), logged_in_user=logged_in_user)

    def delete_teacher():
        if not messagebox.askyesno("Confirm Delete",
                                   f"Delete {teacher.get_display_name()}?"):
            return
        import modules.teachers as teachers_module
        teachers_module.delete(teacher.id)
        frame.pack_forget()
        back_to(window)

    def go_back():
        frame.pack_forget()
        back_to(window)

    theme.secondary_button(content, "Edit", go_edit)
    theme.secondary_button(content, "Timetable", go_timetable)
    theme.secondary_button(content, "Delete", delete_teacher)
    theme.back_button(content, go_back)

    frame.pack(fill=BOTH, expand=True)
    return frame
