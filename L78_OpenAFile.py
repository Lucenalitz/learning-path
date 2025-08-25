from tkinter import *
from tkinter import filedialog

def openfile():
    filepath = filedialog.askopenfilename(initialdir="C:\\Users\\luigi\\OneDrive\\Área de Trabalho",
                                          title="Open File",
                                          filetypes=(("Text Files","*.txt"),
                                          ("All Files","*.*")))
    file = open(filepath,'r')
    print(file.read())
    file.close()

window = Tk()

button = Button(text="Open",command=openfile)
button.pack()

window.mainloop()