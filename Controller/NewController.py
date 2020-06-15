from tkinter import messagebox
from tkinter import filedialog
import pandas as pd

from datetime import datetime
import xlrd

from Bot.FacebookWebBot import *


class FacebookUsers:
    def __init__(self, email, password, browser):
        self.email = email
        self.browser = browser
        self.password = password
        browser.login(email, password)

    # creating list        


facebookBots = []


def getAccounts():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    cigar_file = pd.read_excel(import_filename)
    for row in cigar_file.index:
        email = cigar_file['Email'][row]
        password = cigar_file['Password'][row]
        facebookBots.append(FacebookUsers(email, password, FacebookBot()))


# Mass comment on page

def getSheets(import_filename):
    xl = pd.ExcelFile(import_filename)
    return xl.sheet_names


def import_cigar():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Comment threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    for sheet in sheets:
        print("Sub threat start-->", sheet, datetime.now().strftime("%H:%M:%S"))

        comment_on_post(import_filename, sheet)

        print("Sub threat end-->", sheet, datetime.now().strftime("%H:%M:%S"))

    print("Comment threat end-->" + datetime.now().strftime("%H:%M:%S"))


def comment_on_post(filename, sheet):
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        comment = cigar_file['Comment'][row]
        email = cigar_file['Email'][row]
        bot = find_bot(email)
        bot.browser.commentInPost(url, comment)
        # time.sleep(100)


def find_bot(email):
    for x in facebookBots:
        if x.email == email:
            print(email)
            return x
    return None


# Mass share - Bot find hiigeegui

def share_post():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Share threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    index = 0
    for sheet in sheets:
        print("Sub threat start-->", sheet, datetime.now().strftime("%H:%M:%S"))

        share_from_sheet(import_filename, sheet, index)
        index = index + 1

        print("Sub threat end-->", sheet, datetime.now().strftime("%H:%M:%S"))
    print("Share successfully!")
    print("Share threat end-->" + datetime.now().strftime("%H:%M:%S"))


def share_from_sheet(filename, sheet, index):
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        email = cigar_file['Email'][row]
        bot = find_bot(email)
        bot.browser.sharePost(url)


# Watch Live BroadCast


def watch_live():
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    print("Comment threat start-->" + datetime.now().strftime("%H:%M:%S"))
    sheets = getSheets(import_filename)
    for sheet in sheets:
        print("Sub threat start-->", sheet, datetime.now().strftime("%H:%M:%S"))

        watch_live_from_excel(import_filename, sheet)

        print("Sub threat end-->", sheet, datetime.now().strftime("%H:%M:%S"))

    print("Comment threat end-->" + datetime.now().strftime("%H:%M:%S"))


def watch_live_from_excel(filename, sheet):
    cigar_file = pd.read_excel(filename, sheet_name=sheet)

    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        email = cigar_file['Email'][row]
        text = cigar_file['Text'][row]
        bot = find_bot(email)
        # bot.browser.watchLive(url)
        bot.browser.commentLive(url, text)
        time.sleep(0.5)
