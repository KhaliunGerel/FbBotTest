from tkinter import messagebox
from tkinter import filedialog
import pandas as pd

from datetime import datetime
import xlrd

from Bot.FacebookWebBot import *


# Code to add widgets will go here...

def helloCallBack():
    messagebox.showinfo("Hello Python", "Hello World")


def commentOnSinglePost(email, password, post, comment):
    bot = FacebookBot()
    bot.login(email, password)
    bot.commentInPost(post, comment)
    bot.logout()
    bot.closeDriver()


# Mass comment on page

def import_cigar():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Comment threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    for sheet in sheets:
        print("Sub threat start-->", sheet, datetime.now().strftime("%H:%M:%S"))
        comment_on_post(import_filename, sheet)
        print("Sub threat end-->", sheet, datetime.now().strftime("%H:%M:%S"))
    print("Comment successfully!")
    print("Comment threat end-->", "1000 comment - " + datetime.now().strftime("%H:%M:%S"))


def getSheets(import_filename):
    xl = pd.ExcelFile(import_filename)
    return xl.sheet_names


# Get username and password from excel

def get_user_and_login(userBot, cigar_file):
    email = cigar_file["Username"][0]
    password = cigar_file["Password"][0]
    userBot.login(email, password)


def comment_on_post(filename, sheet):
    newBot = FacebookBot()
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    get_user_and_login(newBot, cigar_file)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        comment = cigar_file['Comment'][row]
        newBot.commentInPost(url, comment)

    newBot.closeDriver()


# Mass post to page

def post_to_page():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Post threat start-->" + datetime.now().strftime("%H:%M:%S"))
    newBot = FacebookBot()
    cigar_file = pd.read_excel(import_filename, sheet_name="Sheet1")

    get_user_and_login(newBot, cigar_file)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        text = cigar_file['Post'][row]

        newBot.postTextToURL(text, url)

    # newBot.post_image_to_page()
    newBot.closeDriver()
    print("Post successfully!")
    print("Post threat end-->" + datetime.now().strftime("%H:%M:%S"))


def post_image_to_page():
    newBot = FacebookBot()
    newBot.postImageInGroup("https://mbasic.facebook.com/groups/oneepisodeanime", "text",
                            "/Users/khaliun/Desktop/Selection/FacebookBot-master/image1.png")
    print(os.getcwd())


# Mass like on page

def like_on_post():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Like threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    for sheet in sheets:
        like_from_sheet(import_filename, sheet)
    print("Like successfully!")
    print("Like threat end-->" + datetime.now().strftime("%H:%M:%S"))


def like_from_sheet(filename, sheet):
    newBot = FacebookBot()
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    get_user_and_login(newBot, cigar_file)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        newBot.likeInPost(url)

    newBot.closeDriver()


# Mass share

def share_post():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Share threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    for sheet in sheets:
        share_from_sheet(import_filename, sheet)
    print("Share successfully!")
    print("Share threat end-->" + datetime.now().strftime("%H:%M:%S"))


def share_from_sheet(filename, sheet):
    newBot = FacebookBot()
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    get_user_and_login(newBot, cigar_file)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        newBot.sharePost(url)

    newBot.closeDriver()


def save_cigar(cigar, import_filename):
    print("save_cigar started")
    try:
        cigar_table = pd.read_excel(import_filename, sheet_name='Sheet1')  # import master file if exists
        cigar_table = pd.concat([cigar_table, cigar], ignore_index=True).drop_duplicates(
            keep=False)  # merge new file with master file
    except Exception as e:
        cigar_table = cigar  # set cigar table to new file if no master file found
    cigar_table.to_excel(import_filename, index=False)  # save/update master file
