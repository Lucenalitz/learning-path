from tkinter import *
from tkinter import colorchooser # Submodule

def click():
    color = colorchooser.askcolor()
    print(color)
    colorHex = color[1]
    print(colorHex)
    window.config(bg=colorHex) # Change background color

window = Tk()
window.geometry('420x420')

button = Button(text='Click me',command=click)
button.pack()

window.mainloop()