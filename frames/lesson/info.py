from tkinter import Frame, Label, BOTH

import theme


def show(window, lesson, cls, back_to):
    window.title("Lesson Information")
    window.geometry("480x480")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Lesson Information")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=40, pady=24)

    name = lesson if lesson else "Unknown Lesson"
    Label(content, text=name, font=("Segoe UI", 12, "bold"),
          bg=theme.BG, fg="#222222").pack(pady=(0, 20))

    def go_edit():
        frame.pack_forget()
        import frames.lesson.form as lesson_form
        lesson_form.show(window, lesson, cls, lambda w: show(w, lesson, cls, back_to))

    def go_back():
        frame.pack_forget()
        back_to(window)

    theme.secondary_button(content, "Edit", go_edit)
    theme.back_button(content, go_back)

    frame.pack(fill=BOTH, expand=True)
    return frame
