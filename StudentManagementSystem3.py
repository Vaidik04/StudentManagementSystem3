from tkinter import *
from tkinter import ttk
import tkinter.messagebox
import pymysql


class student:

    def __init__(self, root):
        self.root = root
        blank_space = " "
        self.root.title(200 * blank_space + "Student Database Management System")
        self.root.geometry("1350x800+0+0")


        MainFrame = Frame(self.root, bd=10, width=1350, height=700, relief=RIDGE, bg="cadet blue")
        MainFrame.grid()

        TopFrame = Frame(MainFrame, bd=5, width=1340, height=50, relief=RIDGE)
        TopFrame.grid(row=2, column=0)

        TitleFrame = Frame(MainFrame, bd=5, width=1340, height=100, relief=RIDGE)
        TitleFrame.grid(row=0, column=0)

        TopFrame2 = Frame(MainFrame, bd=5, width=1340, height=450, relief=RIDGE)
        TopFrame2.grid(row=1, column=0)

        LeftFrame = Frame(TopFrame2, bd=5, width=1340, height=100, relief=RIDGE)
        LeftFrame.grid(row=0, column=0)


if __name__=='__main__':
    root = Tk()
    application = student(root)
    root.mainloop()