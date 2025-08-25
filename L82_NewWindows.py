from tkinter import *

def create_window():
    new_window = Tk()           # Toplevel() = New window 'on top ' of other windows, linked to a 'bottom' window.
                                # Tk() = New independant window.
    old_window.destroy()        # Close out of old window

old_window = Tk()

Button(old_window,text="Create new Window",command=create_window).pack()

old_window.mainloop()