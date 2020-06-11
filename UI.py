import tkinter as tk
from tkinter import ttk

from CommentPage import *
from MassComment import *
from StartPage import *
from PostPage import *
from MassLike import *
from MassShare import *
from LiveComment import *
from Main import *

import pages_constant

LARGE_FONT = ("Verdana", 12)


class App(tk.Tk):

    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        container = tk.Frame(self)

        container.pack(padx=100, pady=100, side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for F in (Main, StartPage, MassLike, MassComment, PostPage, MassShare, LiveComment):
            page_name = F.__name__
            frame = F(parent=container, controller=self)

            self.frames[page_name] = frame

            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(pages_constant.Main)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()

    def close_window(self):
        self.quit()


app = App()
app.mainloop()
