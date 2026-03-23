from tkinter import Frame, Label, Entry, Listbox, StringVar, Scrollbar, BOTH, X, Y, LEFT, RIGHT, END

import theme
import modules.classes as classes_module


def show(window, back_to, user=None):
    window.title("Class List")
    window.geometry("600x500")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Class List")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=24, pady=16)

    search_var = StringVar()

    Label(content, text="Search", font=("Segoe UI", 9),
          bg=theme.BG, fg="#444444", anchor="w").pack(fill=X)
    Entry(content, textvariable=search_var, font=("Segoe UI", 10),
          relief="solid", bd=1).pack(fill=X, pady=(2, 10))

    list_frame = Frame(content, bg=theme.BG)
    list_frame.pack(fill=BOTH, expand=True)

    scrollbar = Scrollbar(list_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox = Listbox(list_frame, font=("Segoe UI", 10), relief="solid", bd=1,
                      yscrollcommand=scrollbar.set, activestyle="none",
                      selectbackground=theme.ACCENT, selectforeground="white")
    listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=listbox.yview)

    is_teacher = user and getattr(user, "type", None) == "teacher" and not getattr(user, "admin", False)
    all_classes = classes_module.get()
    if is_teacher:
        teacher_lessons = user.get_timetable()
        teacher_class_ids = {l.class_id for l in teacher_lessons}
        all_classes = [c for c in all_classes if c['class_id'] in teacher_class_ids]
    items = [f"{c['subject']} ({c['class_id']})" for c in all_classes]

    def update_list(*args):
        query = search_var.get().strip().lower()
        listbox.delete(0, END)
        for item in items:
            if query in item.lower():
                listbox.insert(END, item)

    search_var.trace_add("write", update_list)
    update_list()

    btn_frame = Frame(content, bg=theme.BG)
    btn_frame.pack(fill=X, pady=(12, 0))

    is_admin = user and getattr(user, "admin", False)

    def on_select(event):
        if not listbox.curselection():
            return
        value = listbox.get(listbox.curselection()[0])
        class_id = value.split("(")[-1].rstrip(")")
        frame.pack_forget()
        import frames.classes.info as class_info
        class_info.show(window, class_id, None, lambda w: show(w, back_to, user))

    listbox.bind("<Double-Button-1>", on_select)

    def exit_list():
        frame.pack_forget()
        back_to(window)

    if is_admin:
        def add_class():
            frame.pack_forget()
            import frames.classes.form as class_form
            class_form.show(window, None, lambda w: show(w, back_to, user))
        theme.primary_button(btn_frame, "Add Class", add_class)
    theme.back_button(btn_frame, exit_list)

    frame.pack(fill=BOTH, expand=True)
    return frame
