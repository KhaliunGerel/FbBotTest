import tkinter as tk
import pages_constant

from Controller.NewController import *

LARGE_FONT = ("Verdana", 12)


class LiveComment(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Comment on Live Broadcast", font=LARGE_FONT)
        label.pack(padx=20, pady=30)

        button_insert = tk.Button(self, text="Select file",
                                  command=lambda: watch_live())
        button_insert.pack()

        button = tk.Button(self, text="Back to Home",
                           command=lambda: controller.show_frame(pages_constant.StartPage))
        button.pack(side=tk.BOTTOM)
