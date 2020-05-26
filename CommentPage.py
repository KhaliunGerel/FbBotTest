import tkinter as tk
import pages_constant

from Controller.MainController import *

LARGE_FONT = ("Verdana", 12)


class CommentPage(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Write comment on post", font=LARGE_FONT)
        label.pack(padx=20, pady=30)

        form_control = tk.Frame(self)
        form_control.pack()
        username_label = tk.Label(form_control, text="Username")
        username_label.pack(side=tk.LEFT)
        username = tk.StringVar()
        username_entry = tk.Entry(form_control, textvariable=username)
        username_entry.pack(side=tk.RIGHT)

        form_control = tk.Frame(self)
        form_control.pack()
        password_label = tk.Label(form_control, text="Password")
        password_label.pack(side=tk.LEFT)
        password = tk.StringVar()
        password_entry = tk.Entry(form_control, textvariable=password)
        password_entry.pack(side=tk.RIGHT)

        form_control = tk.Frame(self)
        form_control.pack()
        post_label = tk.Label(form_control, text="Post url")
        post_label.pack(side=tk.LEFT)
        posturl = tk.StringVar()
        post_entry = tk.Entry(form_control, textvariable=posturl)
        post_entry.pack(side=tk.RIGHT)

        form_control = tk.Frame(self)
        form_control.pack()
        comment_label = tk.Label(form_control, text="Comment")
        comment_label.pack(side=tk.LEFT)
        comment = tk.StringVar()
        comment_entry = tk.Entry(form_control, textvariable=comment)
        comment_entry.pack(side=tk.RIGHT)

        button = tk.Button(self, text="Submit",
                           command=lambda: commentOnSinglePost(username.get(), password.get(), posturl.get(), comment.get()))
        button.pack(padx=20, pady=30)

        button = tk.Button(self, text="Back to Home",
                           command=lambda: controller.show_frame(pages_constant.StartPage))
        button.pack(side=tk.BOTTOM)
