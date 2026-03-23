from tkinter import Frame, Label, Entry, Listbox, StringVar, Scrollbar, BOTH, X, Y, LEFT, RIGHT, END

import theme
import modules.teachers as teachers_module


def show(window, back_to, logged_in_user=None):
    window.title("Teacher Lookup")
    window.geometry("600x500")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Teacher Lookup")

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

    all_teachers = teachers_module.get()
    items = [t.get_display_name() for t in all_teachers]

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

    def on_select(event):
        if not listbox.curselection():
            return
        value = listbox.get(listbox.curselection()[0])
        user_id = value.split("(")[-1].rstrip(")")
        clicked = None
        for t in all_teachers:
            if str(t.id) == str(user_id):
                clicked = t
                break
        if not clicked:
            return
        frame.pack_forget()
        import frames.teacher.info as teacher_info
        teacher_info.show(window, clicked, lambda w: show(w, back_to, logged_in_user), logged_in_user=logged_in_user)

    listbox.bind("<Double-Button-1>", on_select)

    def add_teacher():
        frame.pack_forget()
        import frames.teacher.form as teacher_form
        from classes.teacher import Teacher
        new_teacher = Teacher(None, "", "", "")
        teacher_form.show(window, new_teacher, lambda w: show(w, back_to, logged_in_user), is_new=True)

    def exit_lookup():
        frame.pack_forget()
        back_to(window)

    theme.primary_button(btn_frame, "Add Teacher", add_teacher)
    theme.secondary_button(btn_frame, "Exit", exit_lookup)

    frame.pack(fill=BOTH, expand=True)
    return frame
