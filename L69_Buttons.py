from tkinter import *

# Button = You click it, then it does stuff.

count = 0

def click():
    global count
    count += 1
    print(count)

window = Tk()

photo = PhotoImage(file='Like.png')

button = Button(window,
                text="Click me!",
                command=click,
                font=("Comic Sans",30),
                fg="cyan",
                bg="black",
                activeforeground="cyan",
                activebackground="black",
                state=ACTIVE,
                image=photo,
                compound='left')
button.pack()

window.mainloop()