import tkinter as tk
import pages_constant

from Controller.MainController import *

LARGE_FONT = ("Verdana", 12)


class PostPage(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Post on Page", font=LARGE_FONT)
        label.pack(padx=20, pady=30)

        button_insert = tk.Button(self, text="Select file",
                                  command=lambda: print("Post Page"))
        # command=lambda: post_to_page())
        button_insert.pack()

        button = tk.Button(self, text="Back to Home",
                           command=lambda: controller.show_frame(pages_constant.StartPage))
        button.pack(side=tk.BOTTOM)
