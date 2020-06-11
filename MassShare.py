import tkinter as tk
import pages_constant

from Controller.NewController import *

LARGE_FONT = ("Verdana", 12)


class MassShare(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Share post", font=LARGE_FONT)
        statusLabel = tk.Label(self, )
        label.pack(padx=20, pady=30)

        button_insert = tk.Button(self, text="Select file",
                                  command=lambda: share_post())
        # command=lambda: share_post())
        button_insert.pack()

        button = tk.Button(self, text="Back to Home",
                           command=lambda: controller.show_frame(pages_constant.StartPage))
        button.pack(side=tk.BOTTOM)
