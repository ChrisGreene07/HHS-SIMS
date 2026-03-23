from tkinter import Frame, Label, BOTH, messagebox

import theme


def show(window, go_back):
    window.title("Data Management")
    window.geometry("380x400")

    frame = Frame(window, bg=theme.BG)
    theme.show_header(frame, "Data Management")

    content = Frame(frame, bg=theme.BG)
    content.pack(fill=BOTH, expand=True, padx=50, pady=24)

    Label(content, text="Data Management",
          font=("Segoe UI", 12, "bold"), bg=theme.BG, fg="#222222").pack(pady=(0, 2))
    Label(content, text="Import, export or wipe system data",
          font=("Segoe UI", 9), bg=theme.BG, fg="#777777").pack(pady=(0, 16))

    def import_data():
        messagebox.showinfo("Import Data", "Import Data functionality coming soon.")

    def export_data():
        messagebox.showinfo("Export Data", "Export Data functionality coming soon.")

    def wipe_data():
        confirm = messagebox.askyesno(
            "Wipe Data",
            "Are you sure you want to wipe all data? This action cannot be undone.",
            icon="warning"
        )
        if confirm:
            messagebox.showinfo("Wipe Data", "Wipe Data functionality coming soon.")

    theme.secondary_button(content, "Import Data", import_data)
    theme.secondary_button(content, "Export Data", export_data)
    theme.secondary_button(content, "Wipe Data", wipe_data)
    theme.back_button(content, lambda: _go_back(frame, window, go_back))

    frame.pack(fill=BOTH, expand=True)
    return frame


def _go_back(frame, window, go_back):
    frame.pack_forget()
    go_back(window)
