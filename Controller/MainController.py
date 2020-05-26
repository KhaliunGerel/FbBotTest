from tkinter import messagebox
from tkinter import filedialog
import pandas as pd
import xlrd

from Bot.FacebookWebBot import *

bot = FacebookBot()


# bot.set_page_load_timeout(1000)


# Code to add widgets will go here...

def helloCallBack():
    messagebox.showinfo("Hello Python", "Hello World")


def commentOnSinglePost(email, password, posturl, comment):
    # postUrl = "https://www.facebook.com/WorldFoodProgramme/photos/a.59121880177/10156987030920178"
    bot.login(email, password)
    bot.commentInPost(posturl, comment)
    bot.logout()


def import_cigar(email, password):
    # select a file to import
    import_filename = filedialog.askopenfilename(initialdir="/", title="Select a file",
                                                 filetypes=(("excel files", "*.xlsx"), ("all files", "*.*")))
    # cigar_file = pd.read_excel(import_filename)  # import file
    # save_cigar(cigar_file, import_filename)  # save file
    read_cigar(import_filename, email, password)
    print("Import successfully!")


def save_cigar(cigar, import_filename):
    print("save_cigar started")
    try:
        cigar_table = pd.read_excel(import_filename, sheet_name='Sheet1')  # import master file if exists
        cigar_table = pd.concat([cigar_table, cigar], ignore_index=True).drop_duplicates(
            keep=False)  # merge new file with master file
    except Exception as e:
        cigar_table = cigar  # set cigar table to new file if no master file found
    cigar_table.to_excel(import_filename, index=False)  # save/update master file


def read_cigar(filename, email, password):
    cigar_file = pd.read_excel(filename, sheet_name='Sheet1')

    bot.login(email, password)
    # print(cigar_file)
    for row in cigar_file.index:
        url = cigar_file['Url'][row]
        comment = cigar_file['Comment'][row]

        bot.commentInPost(url, comment)

    bot.logout()
