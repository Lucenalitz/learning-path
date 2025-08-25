# Graphical
# User
# Interface

from tkinter import *

# Widgets = GUI elements: Buttons, textboxes, labels, images.
# Windows = Serves as a container to hold or contain these widgets.

window = Tk() # Instantiante an instance of a window.
window.geometry("420x420")
window.title("Luigi's first GUI program")

icon = PhotoImage(file="Rocket.png")
window.iconphoto(True,icon)

window.config(background="Black") # Or you can use a hex color 

window.mainloop() # Place window on computer screen, listen for events.