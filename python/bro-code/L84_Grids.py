# grid() = Geometry manager that organizes in a table-like structure in a parent.

from tkinter import *

window = Tk()

titleLable = Label(window,text="Enter your info: ",font=("Times New Roman",25)).grid(row=0,column=0,columnspan=2)

firstNameLabel = Label(window,text="First Name: ",width=30,bg='light blue').grid(row=1,column=0)
firstNameEntry = Entry(window).grid(row=1,column=1)

lastNameLabel = Label(window,text="Last Name: ",width=20,bg="light green").grid(row=2,column=0)
lastNameEntry = Entry(window).grid(row=2,column=1)

emailLabel = Label(window,text="Email: ",width=10,bg="Light gray").grid(row=3,column=0)
emailEntry = Entry(window).grid(row=3,column=1)

submitButton = Button(window,text="Submit").grid(row=4,column=0,columnspan=2)

window.mainloop()