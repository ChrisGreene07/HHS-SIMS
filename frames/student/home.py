from tkinter import Frame, Label, BOTH

import theme


def show(window, user=None):
    window.title("Student Home")
    window.geometry("380x260")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Student Home")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=24)

    name = user.get_full_name() if user else "Student"
    Label(content, text=f"Welcome, {name}",
          font=("Segoe UI", 12, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 4))

    Label(content, text="What would you like to do?",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 16))

    def go_timetable():
        frame.pack_forget()
        import frames.timetable.timetable as timetable
        timetable.show(window, user, lambda w: show(w, user))

    def logout():
        frame.pack_forget()
        _go_main(window)

    theme.nav_button(content, "My Timetable", go_timetable)
    theme.logout_button(content, logout)

    frame.pack(fill=BOTH, expand=True)
    return frame


def _go_main(window):
    import frames.main_screen as main_screen
    main_screen.show(window)

