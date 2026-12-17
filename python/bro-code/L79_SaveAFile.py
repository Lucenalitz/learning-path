from tkinter import *
from tkinter import filedialog

def savefile():
    file = filedialog.asksaveasfile(defaultextension='.txt',
                                    filetypes=[
                                        ("Text file",".txt"),
                                        ("HTML file",".html"),
                                        ("All files",'.*')
                                    ])
    if file is None:
        return
    filetext = str(text.get(1.0,END))
    #filetext = input("Enter some text I guess: ") # Use this if you want to use the console window to write text.
    file.write(filetext)
    file.close()

window = Tk()

button = Button(text='Save',command=savefile)
button.pack()

text = Text(window)
text.pack()

window.mainloop()