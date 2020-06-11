import tkinter as tk
import pages_constant

from Controller.NewController import *

LARGE_FONT = ("Verdana", 12)


class Main(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        label = tk.Label(self, text="Select accounts' excel", font=LARGE_FONT)
        label.pack(padx=20, pady=30)

        button_insert = tk.Button(self, text="Select file",
                                  command=lambda: self.getAcc())
        button_insert.pack()

    def getAcc(self):
        getAccounts()
        self.controller.show_frame(pages_constant.StartPage)
