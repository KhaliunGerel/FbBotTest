import tkinter as tk
import pages_constant

from Controller.MainController import *

LARGE_FONT = ("Verdana", 12)


class StartPage(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        label = tk.Label(self, text="Facebook Bot")
        label.pack(padx=20, pady=30)

        button = tk.Button(self, text="Post auto mass comment", command=lambda: controller.show_frame(pages_constant.MassComment))
        button.pack(padx=20, pady=10)

        button = tk.Button(self, text="Comment on Post",
                           command=lambda: controller.show_frame(pages_constant.CommentPage))
        button.pack(padx=20, pady=10)

        button = tk.Button(self, text="Quit", command=lambda: controller.close_window())
        button.pack(padx=20, pady=10)

