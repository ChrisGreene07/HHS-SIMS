from tkinter import (Frame, Label, Button, StringVar,
                      Scrollbar, Canvas, BOTH, X, Y, LEFT, RIGHT, VERTICAL, NW)
from json import load, dump

import theme


DAYS    = ["Mon", "Tue", "Wed", "Thu", "Fri"]
PERIODS = ["Reg", "1", "2", "3", "4", "5"]
PERIOD_LABEL = {
    "Reg": "Reg", "1": "P1", "2": "P2",
    "3": "P3",   "4": "P4", "5": "P5",
}


def show(window, user, back_to):
    user_type = getattr(user, "type", "teacher")
    title_suffix = "Student" if user_type == "student" else "Teacher"
    window.title(f"Edit Timetable ({title_suffix})")
    window.geometry("860x600")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, f"Edit Timetable ({title_suffix})")

    with open("data/timetable.txt", "r") as f:
        all_timetable = load(f)
    with open("data/classes.txt", "r") as f:
        all_classes = {c["class_id"]: c for c in load(f)}

    if user_type == "student":
        with open("data/student_class.txt", "r") as f:
            sc_data = load(f)
        user_class_ids = {
            e["classId"] for e in sc_data
            if str(e["studentId"]) == str(user.id)
        }

        def is_user_entry(e):
            return e["class_id"] in user_class_ids
    else:
        def is_user_entry(e):
            return str(e.get("teacher_id", "")) == str(user.id)

    top = Frame(frame, bg=theme.BG)
    top.pack(fill=X, padx=12, pady=(8, 4))

    week_var = StringVar(value="1")

    def go_back():
        frame.pack_forget()
        back_to(window)

    Button(top, text="Cancel", font=("Segoe UI", 9),
           bg="white", fg="#222222", relief="solid", bd=1,
           padx=14, pady=4, cursor="hand2",
           command=go_back).pack(side=RIGHT, padx=(6, 0))
    Button(top, text="Save", font=("Segoe UI", 9, "bold"),
           bg="#222222", fg="white", activebackground="#444444",
           relief="flat", padx=14, pady=4, cursor="hand2",
           command=go_back).pack(side=RIGHT)

    w1_btn = Button(top, text="Week 1", font=("Segoe UI", 9, "bold"),
                    bg="#222222", fg="white", relief="flat", padx=14, pady=4,
                    cursor="hand2")
    w1_btn.pack(side=LEFT, padx=(0, 4))
    w2_btn = Button(top, text="Week 2", font=("Segoe UI", 9),
                    bg="white", fg="#222222", relief="solid", bd=1,
                    padx=14, pady=4, cursor="hand2")
    w2_btn.pack(side=LEFT)

    body = Frame(frame, bg=theme.BG)
    body.pack(fill=BOTH, expand=True, padx=12, pady=(0, 12))

    grid_outer = Frame(body, bg=theme.BG, relief="solid", bd=1)
    grid_outer.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 8))

    grid_frame = Frame(grid_outer, bg=theme.BG)
    grid_frame.pack(fill=BOTH, expand=True, padx=2, pady=2)

    right = Frame(body, bg=theme.BG, relief="solid", bd=1, width=260)
    right.pack(side=RIGHT, fill=Y)
    right.pack_propagate(False)

    right_header = Frame(right, bg=theme.BG)
    right_header.pack(fill=X, padx=10, pady=(10, 6))
    Label(right_header, text="Enrolled Classes" if user_type == "student" else "Assigned Classes",
          font=("Segoe UI", 10, "bold"), bg=theme.BG, fg="#222222").pack(side=LEFT)

    def open_add():
        frame.pack_forget()
        import frames.timetable.add_event as add_ev
        add_ev.show(window, user, lambda w: show(w, user, back_to))

    Button(right_header, text="+", font=("Segoe UI", 11, "bold"),
           bg=theme.BG, fg="#222222", activebackground="#e8eaff",
           relief="solid", bd=1, width=2, cursor="hand2",
           command=open_add).pack(side=RIGHT)

    scroll_container = Frame(right, bg=theme.BG)
    scroll_container.pack(fill=BOTH, expand=True, padx=10, pady=(0, 8))

    scrollbar = Scrollbar(scroll_container, orient=VERTICAL)
    scrollbar.pack(side=RIGHT, fill=Y)

    list_canvas = Canvas(scroll_container, bg=theme.BG, highlightthickness=0,
                         yscrollcommand=scrollbar.set)
    list_canvas.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=list_canvas.yview)

    list_frame = Frame(list_canvas, bg=theme.BG)
    list_canvas_window = list_canvas.create_window((0, 0), window=list_frame, anchor="nw")

    def _on_frame_resize(e):
        list_canvas.configure(scrollregion=list_canvas.bbox("all"))
        list_canvas.itemconfig(list_canvas_window, width=list_canvas.winfo_width())
    list_frame.bind("<Configure>", _on_frame_resize)

    def _on_canvas_resize(e):
        list_canvas.itemconfig(list_canvas_window, width=e.width)
    list_canvas.bind("<Configure>", _on_canvas_resize)

    def _on_mousewheel(e):
        list_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
    list_canvas.bind_all("<MouseWheel>", _on_mousewheel)

    def draw_grid():
        for w in grid_frame.winfo_children():
            w.destroy()

        wk = int(week_var.get())
        grid = {}
        for e in all_timetable:
            if is_user_entry(e) and int(e.get("week", 0)) == wk:
                key = (e["day"], str(e["period"]))
                grid.setdefault(key, []).append(e)

        grid_frame.grid_columnconfigure(0, weight=0)
        for col in range(1, len(DAYS) + 1):
            grid_frame.grid_columnconfigure(col, weight=1)
        for row in range(len(PERIODS) + 1):
            grid_frame.grid_rowconfigure(row, weight=1)

        Label(grid_frame, text="", bg=theme.BG).grid(
            row=0, column=0, padx=1, pady=1, sticky="nsew")
        for col, day in enumerate(DAYS, 1):
            Label(grid_frame, text=day, font=("Segoe UI", 9, "bold"),
                  bg="#4f6ef7", fg="white", relief="flat",
                  pady=4).grid(row=0, column=col, padx=1, pady=1, sticky="nsew")

        for row, period in enumerate(PERIODS, 1):
            Label(grid_frame, text=PERIOD_LABEL.get(period, period),
                  font=("Segoe UI", 8, "bold"), bg="#dddddd", fg="#333333",
                  pady=4).grid(row=row, column=0, padx=1, pady=1, sticky="nsew")

            for col, day in enumerate(DAYS, 1):
                entries = grid.get((day, period), [])
                if entries:
                    e = entries[0]
                    cls_info = all_classes.get(e["class_id"], {})
                    subject = cls_info.get("subject", "")
                    text = f"{e['class_id']}\n{subject}\n{e.get('room_id', '')}".strip()
                    bg = "#d0e8ff"
                else:
                    text, bg = "", "white"

                Label(grid_frame, text=text, font=("Segoe UI", 8),
                      bg=bg, relief="solid", bd=1,
                      justify="left", anchor="nw", wraplength=100).grid(
                    row=row, column=col, padx=1, pady=1, sticky="nsew")

    def draw_list():
        for w in list_frame.winfo_children():
            w.destroy()

        if user_type == "student":
            with open("data/student_class.txt", "r") as f:
                sc_data = load(f)
            enrolled = [
                e["classId"] for e in sc_data
                if str(e["studentId"]) == str(user.id)
            ]
            for class_id in sorted(enrolled):
                cls_info = all_classes.get(class_id, {})
                subject  = cls_info.get("subject", "")
                row = Frame(list_frame, bg=theme.BG)
                row.pack(fill=X, pady=2)
                info = class_id
                if subject:
                    info += f"\n{subject}"
                Label(row, text=info, font=("Segoe UI", 8),
                      bg=theme.BG, fg="#222222",
                      justify="left", anchor="w").pack(side=LEFT, fill=X, expand=True)

                def remove_class(cid=class_id):
                    import modules.classes as classes_module
                    classes_module.remove_student_from_class(user.id, cid)
                    user._timetable = None
                    frame.pack_forget()
                    show(window, user, back_to)

                Button(row, text="Remove", font=("Segoe UI", 8),
                       bg="#cc0000", fg="white", activebackground="#990000",
                       relief="flat", padx=8, pady=2, cursor="hand2",
                       command=remove_class).pack(side=RIGHT, padx=(4, 0))
        else:
            wk = int(week_var.get())
            user_entries = [
                (i, e) for i, e in enumerate(all_timetable)
                if is_user_entry(e) and int(e.get("week", 0)) == wk
            ]
            for orig_idx, e in user_entries:
                cls_info = all_classes.get(e["class_id"], {})
                subject  = cls_info.get("subject", "")
                row = Frame(list_frame, bg=theme.BG)
                row.pack(fill=X, pady=2)
                info = f"{e['day']} P{e['period']}  {e['class_id']}"
                if subject:
                    info += f"\n{subject}"
                Label(row, text=info, font=("Segoe UI", 8),
                      bg=theme.BG, fg="#222222",
                      justify="left", anchor="w").pack(side=LEFT, fill=X, expand=True)

                def remove(idx=orig_idx):
                    all_timetable.pop(idx)
                    with open("data/timetable.txt", "w") as f:
                        dump(all_timetable, f, indent=2)
                    user._timetable = None
                    draw_list()
                    draw_grid()

                Button(row, text="Remove", font=("Segoe UI", 8),
                       bg="#cc0000", fg="white", activebackground="#990000",
                       relief="flat", padx=8, pady=2, cursor="hand2",
                       command=remove).pack(side=RIGHT, padx=(4, 0))

    def set_week(w):
        week_var.set(w)
        if w == "1":
            w1_btn.config(bg="#222222", fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
            w2_btn.config(bg="white",   fg="#222222", relief="solid", font=("Segoe UI", 9))
        else:
            w2_btn.config(bg="#222222", fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
            w1_btn.config(bg="white",   fg="#222222", relief="solid", font=("Segoe UI", 9))
        draw_grid()
        draw_list()

    w1_btn.config(command=lambda: set_week("1"))
    w2_btn.config(command=lambda: set_week("2"))

    draw_grid()
    draw_list()

    frame.pack(fill=BOTH, expand=True)
    return frame