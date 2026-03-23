from tkinter import Frame, Label, Button, StringVar, OptionMenu, BOTH, X, LEFT
from json import load, dump

import theme
import modules.classes as classes_module


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
PERIODS = ["Reg", "1", "2", "3", "4", "5"]


def show(window, user, back_to):
    is_student = getattr(user, "type", None) == "student"
    window.title("Add Timetable Event")
    window.geometry("420x440")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Enroll in Class" if is_student else "Add Event")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=32, pady=20)

    with open("data/classes.txt", "r") as f:
        classes_data = load(f)

    if is_student:
        # Only show classes the student is NOT already enrolled in
        with open("data/student_class.txt", "r") as f:
            sc_data = load(f)
        enrolled = {e["classId"] for e in sc_data if str(e["studentId"]) == str(user.id)}
        class_ids = sorted(c["class_id"] for c in classes_data if c["class_id"] not in enrolled)
    else:
        class_ids = sorted(c["class_id"] for c in classes_data)

    if not class_ids:
        Label(content, text="No available classes to enroll in.",
              font=("Segoe UI", 9), bg=theme.BG, fg="#cc0000").pack(pady=(0, 16))
        Button(content, text="Cancel", font=("Segoe UI", 10),
               bg="white", fg="#222222", activebackground="#e8eaff",
               relief="solid", bd=1, pady=8, cursor="hand2",
               command=lambda: (frame.pack_forget(), back_to(window))).pack(fill=X)
        frame.pack(fill=BOTH, expand=True)
        return frame

    Label(content,
          text="Select a class to enroll in:" if is_student else "Add a timetable event",
          font=("Segoe UI", 11, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 20))

    class_var = StringVar(value=class_ids[0])

    def make_field(label_text, var, choices):
        row = Frame(content, bg=theme.BG)
        row.pack(fill=X, pady=5)
        Label(row, text=label_text, font=("Segoe UI", 9),
              bg=theme.BG, fg="#555555", width=8, anchor="w").pack(side=LEFT)
        menu = OptionMenu(row, var, *choices)
        menu.config(font=("Segoe UI", 9), bg="white", relief="solid", bd=1,
                    highlightthickness=0, anchor="w")
        menu["menu"].config(font=("Segoe UI", 9))
        menu.pack(side=LEFT, fill=X, expand=True)

    make_field("Class:", class_var, class_ids)

    if not is_student:
        with open("data/rooms.txt", "r") as f:
            rooms_data = load(f)
        room_ids = sorted(r["room_id"] for r in rooms_data if "room_id" in r)
        week_var   = StringVar(value="1")
        day_var    = StringVar(value="Mon")
        period_var = StringVar(value="1")
        room_var   = StringVar(value=room_ids[0] if room_ids else "")
        make_field("Week:",   week_var,   ["1", "2"])
        make_field("Day:",    day_var,    DAYS)
        make_field("Period:", period_var, PERIODS)
        make_field("Room:",   room_var,   room_ids if room_ids else [""])

    error_label = Label(content, text="", font=("Segoe UI", 9),
                        bg=theme.BG, fg="#cc0000")
    error_label.pack(pady=(8, 0))

    def save_event():
        if is_student:
            classes_module.add_student_to_class(user.id, class_var.get())
            user._timetable = None
            frame.pack_forget()
            back_to(window)
        else:
            new_entry = {
                "class_id":   class_var.get(),
                "teacher_id": user.id,
                "room_id":    room_var.get(),
                "week":       int(week_var.get()),
                "day":        day_var.get(),
                "period":     period_var.get(),
            }
            with open("data/timetable.txt", "r") as f:
                all_entries = load(f)
            for e in all_entries:
                if (
                    str(e.get("teacher_id")) == str(user.id) and
                    str(e.get("week"))       == str(new_entry["week"]) and
                    e.get("day")             == new_entry["day"] and
                    str(e.get("period"))     == str(new_entry["period"])
                ):
                    error_label.config(
                        text=f"You already have an event in Week {new_entry['week']}, "
                             f"{new_entry['day']} Period {new_entry['period']}."
                    )
                    return
            all_entries.append(new_entry)
            with open("data/timetable.txt", "w") as f:
                dump(all_entries, f, indent=2)
            user._timetable = None
            frame.pack_forget()
            back_to(window)

    def cancel():
        frame.pack_forget()
        back_to(window)

    btn_row = Frame(content, bg=theme.BG)
    btn_row.pack(fill=X, pady=(20, 0))

    Button(btn_row, text="Enroll" if is_student else "Save",
           font=("Segoe UI", 10, "bold"),
           bg=theme.ACCENT, fg="white", activebackground="#3a56d4",
           activeforeground="white", relief="flat", pady=8, cursor="hand2",
           command=save_event).pack(fill=X, pady=(0, 6))
    Button(btn_row, text="Cancel", font=("Segoe UI", 10),
           bg="white", fg="#222222", activebackground="#e8eaff",
           relief="solid", bd=1, pady=8, cursor="hand2",
           command=cancel).pack(fill=X)

    frame.pack(fill=BOTH, expand=True)
    return frame
