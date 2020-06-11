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
        button.pack(padx=20, pady=5)

        # button = tk.Button(self, text="Post on a page",
        #                    command=lambda: controller.show_frame(pages_constant.PostPage))
        # button.pack(padx=20, pady=5)
        #
        # button = tk.Button(self, text="Like on a post",
        #                    command=lambda: controller.show_frame(pages_constant.MassLike))
        # button.pack(padx=20, pady=5)

        button = tk.Button(self, text="Share post",
                           command=lambda: controller.show_frame(pages_constant.MassShare))
        button.pack(padx=20, pady=5)

        button = tk.Button(self, text="Comment on live",
                           command=lambda: controller.show_frame(pages_constant.LiveComment))
        button.pack(padx=20, pady=5)

        button = tk.Button(self, text="Quit", command=lambda: controller.close_window())
        button.pack(padx=20, pady=10)

