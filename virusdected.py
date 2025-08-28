from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("400x400")
root.resizable(False, False)

def msg():
    messagebox.showwarning("Alert"," Alomly in computer", "Virus Found")

button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=90)

root.mainloop()