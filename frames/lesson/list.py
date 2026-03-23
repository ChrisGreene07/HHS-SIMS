from tkinter import Frame, Label, Listbox, Scrollbar, BOTH, X, Y, LEFT, RIGHT

import theme


def show(window, cls, back_to):
    window.title("Lesson List")
    window.geometry("600x500")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Lesson List")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=24, pady=16)

    Label(content, text=cls if cls else "Unknown Class",
          font=("Segoe UI", 11, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 12))

    list_frame = Frame(content, bg=theme.BG)
    list_frame.pack(fill=BOTH, expand=True)

    scrollbar = Scrollbar(list_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox = Listbox(list_frame, font=("Segoe UI", 10), relief="solid", bd=1,
                      yscrollcommand=scrollbar.set, activestyle="none",
                      selectbackground=theme.ACCENT, selectforeground="white")
    listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=listbox.yview)

    btn_frame = Frame(content, bg=theme.BG)
    btn_frame.pack(fill=X, pady=(12, 0))

    def on_select(event):
        if not listbox.curselection():
            return
        selected = listbox.get(listbox.curselection()[0])
        frame.pack_forget()
        import frames.lesson.info as lesson_info
        lesson_info.show(window, selected, cls, lambda w: show(w, cls, back_to))

    listbox.bind("<<ListboxSelect>>", on_select)

    def add_lesson():
        frame.pack_forget()
        import frames.lesson.form as lesson_form
        lesson_form.show(window, None, cls, lambda w: show(w, cls, back_to))

    def remove_lesson():
        pass

    def go_back():
        frame.pack_forget()
        back_to(window)

    theme.primary_button(btn_frame, "Add Lesson", add_lesson)
    theme.secondary_button(btn_frame, "Remove Lesson", remove_lesson)
    theme.back_button(btn_frame, go_back)

    frame.pack(fill=BOTH, expand=True)
    return frame
