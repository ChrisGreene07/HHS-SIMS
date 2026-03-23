from tkinter import Frame, Label, BOTH

import theme
import frames.student.login as student_login
import frames.teacher.login as teacher_login


def show(window):
    window.title("Hawarden High School")
    window.geometry("380x280")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Sign In")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=30)

    Label(content, text="Who are you logging in as?",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 10))

    def go_student():
        frame.pack_forget()
        student_login.show(window)

    def go_teacher():
        frame.pack_forget()
        teacher_login.show(window)

    theme.secondary_button(content, "Student Login", go_student)
    theme.secondary_button(content, "Teacher Login", go_teacher)

    frame.pack(fill=BOTH, expand=True)
    return frame
