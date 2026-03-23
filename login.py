import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from tkinter import Tk

import theme
import frames.main_screen as main_screen


window = Tk()
window.resizable(False, False)
window.configure(bg=theme.BG)

window.geometry("380x200")

main_screen.show(window)
window.mainloop()
