from tkinter import Frame, Label, BOTH

import theme


def show(window, user=None):
    window.title("Teacher Home")
    is_admin = user and user.admin
    window.geometry("380x540" if is_admin else "380x480")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Teacher Home")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=24)

    name = user.get_full_name() if user else "Teacher"
    role = "Administrator" if is_admin else (user.department or "Teacher") if user else "Teacher"
    Label(content, text=f"Welcome, {name}",
          font=("Segoe UI", 12, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 2))
    Label(content, text=role,
          font=("Segoe UI", 9), bg=theme.BG, fg=theme.ACCENT).pack(pady=(0, 4))

    Label(content, text="What would you like to do?",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 16))

    def go_student_lookup():
        frame.pack_forget()
        import frames.student.lookup as student_lookup
        student_lookup.show(window, lambda w: show(w, user), logged_in_user=user)

    def go_teacher_lookup():
        frame.pack_forget()
        import frames.teacher.lookup as teacher_lookup
        teacher_lookup.show(window, lambda w: show(w, user), logged_in_user=user)

    def go_classes():
        frame.pack_forget()
        import frames.classes.list as class_list
        class_list.show(window, lambda w: show(w, user), user=user)

    def go_timetable():
        frame.pack_forget()
        import frames.timetable.timetable as timetable
        timetable.show(window, user, lambda w: show(w, user), logged_in_user=user)

    def go_data_management():
        frame.pack_forget()
        import frames.teacher.data_management as data_management
        data_management.show(window, lambda w: show(w, user))

    def logout():
        frame.pack_forget()
        _go_main(window)

    theme.secondary_button(content, "Student Lookup", go_student_lookup)
    if user and user.admin:
        theme.secondary_button(content, "Teacher Lookup", go_teacher_lookup)
    theme.secondary_button(content, ("Class List" if user and user.admin else "My Classes"), go_classes)
    theme.secondary_button(content, "My Timetable", go_timetable)
    if user and user.admin:
        theme.secondary_button(content, "Data Management", go_data_management)
    theme.logout_button(content, logout)

    frame.pack(fill=BOTH, expand=True)
    return frame


def _go_main(window):
    import frames.main_screen as main_screen
    main_screen.show(window)
