from tkinter import Frame, Label, Button, StringVar, BOTH, X, LEFT, RIGHT

import theme


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
PERIODS = ["Reg", "1", "2", "3", "4", "5"]
PERIOD_LABEL = {
    "Reg": "Reg", "1": "P1", "2": "P2",
    "3": "P3",   "4": "P4", "5": "P5"
}


def show(window, user, back_to, logged_in_user=None):
    timetable_data = user.get_timetable() if user else []
    display_name = user.get_display_name() if user else "Timetable"

    effective_user = logged_in_user if logged_in_user is not None else user
    is_admin = effective_user and getattr(effective_user, "type", None) == "teacher" and getattr(effective_user, "admin", False)

    window.title(f"Timetable - {display_name}")
    window.geometry("800x600")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Timetable")

    top = Frame(frame, bg=theme.BG)
    top.pack(fill=X, padx=16, pady=(8, 0))

    Label(top, text=display_name,
          font=("Segoe UI", 10, "bold"), bg=theme.BG, fg="#222222").pack(side=LEFT)

    week_var = StringVar(value="1")

    btn_frame = Frame(frame, bg=theme.BG)
    btn_frame.pack(side="bottom", fill=X, padx=16, pady=(0, 12))

    def go_back():
        frame.pack_forget()
        back_to(window)

    theme.back_button(btn_frame, go_back)

    grid_frame = Frame(frame, bg=theme.BG)
    grid_frame.pack(fill=BOTH, expand=True, padx=16, pady=(0, 8))

    def draw_grid():
        for w in grid_frame.winfo_children():
            w.destroy()

        selected_week = str(week_var.get())

        grid = {}
        for lesson in timetable_data:
            if str(lesson.week) == selected_week:
                key = (lesson.day, str(lesson.period))
                if key not in grid:
                    grid[key] = []
                grid[key].append(lesson)

        grid_frame.grid_columnconfigure(0, weight=0)
        for col in range(1, len(DAYS) + 1):
            grid_frame.grid_columnconfigure(col, weight=1)

        for row in range(len(PERIODS) + 1):
            grid_frame.grid_rowconfigure(row, weight=1)

        Label(grid_frame, text="", bg=theme.BG).grid(row=0, column=0, padx=1, pady=1, sticky="nsew")
        for col, day in enumerate(DAYS, 1):
            Label(grid_frame, text=day, font=("Segoe UI", 9, "bold"),
                  bg="#4f6ef7", fg="white", relief="flat",
                  pady=4).grid(row=0, column=col, padx=1, pady=1, sticky="nsew")

        for row, period in enumerate(PERIODS, 1):
            lbl = PERIOD_LABEL.get(period, period)
            Label(grid_frame, text=lbl, font=("Segoe UI", 8, "bold"),
                  bg="#dddddd", fg="#333333",
                  pady=4).grid(row=row, column=0, padx=1, pady=1, sticky="nsew")

            for col, day in enumerate(DAYS, 1):
                lessons = grid.get((day, period), [])

                if lessons:
                    lesson = lessons[0]
                    text = f"{lesson.subject or lesson.class_id}\n{lesson.class_id}\n{lesson.room_id or ''}"
                    bg = "#d0e8ff"
                    cursor = "hand2"
                else:
                    text = ""
                    bg = "white"
                    cursor = "arrow"

                cell = Label(grid_frame, text=text, font=("Segoe UI", 8),
                             bg=bg, relief="solid", bd=1,
                             justify="left", anchor="nw", wraplength=100)
                cell.grid(row=row, column=col, padx=1, pady=1, sticky="nsew")

                if lessons:
                    cell.config(cursor=cursor)
                    lesson_ref = lessons[0]

                    def on_click(e, l=lesson_ref, d=day, p=period, sw=selected_week):
                        frame.pack_forget()
                        import frames.classes.info as class_info
                        class_info.show(window, l.class_id, user, back_to,
                                        week=int(sw), day=d, period=p)
                    cell.bind("<Button-1>", on_click)


    if is_admin:
        def go_edit():
            frame.pack_forget()
            import frames.timetable.edit as edit_tt
            edit_tt.show(window, user, lambda w: show(w, user, back_to, logged_in_user))

        Button(top, text="Edit Timetable", font=("Segoe UI", 9, "bold"),
               bg=theme.ACCENT, fg="white", activebackground="#3a56d4",
               activeforeground="white", relief="flat", padx=12, pady=4,
               cursor="hand2", command=go_edit).pack(side=RIGHT)




    week_frame = Frame(top, bg=theme.BG)
    week_frame.pack(side=LEFT, padx=16)

    w1_btn = Button(week_frame, text="Week 1", font=("Segoe UI", 9, "bold"),
                    relief="flat", bg="#222222", fg="white", padx=10)
    w1_btn.pack(side=LEFT, padx=(0, 4))
    w2_btn = Button(week_frame, text="Week 2", font=("Segoe UI", 9),
                    relief="solid", bd=1, bg="white", fg="#222222", padx=10)
    w2_btn.pack(side=LEFT)

    def set_week(w):
        week_var.set(w)
        if w == "1":
            w1_btn.config(bg="#222222", fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
            w2_btn.config(bg="white",   fg="#222222", relief="solid", bd=1, font=("Segoe UI", 9))
        else:
            w2_btn.config(bg="#222222", fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
            w1_btn.config(bg="white",   fg="#222222", relief="solid", bd=1, font=("Segoe UI", 9))
        draw_grid()

    w1_btn.config(command=lambda: set_week("1"))
    w2_btn.config(command=lambda: set_week("2"))

    draw_grid()
    frame.pack(fill=BOTH, expand=True)
    return frame
