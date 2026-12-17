from tkinter import *

def submit():
    print("The temperature is: " + str(scale.get()) + " degrees C")

window = Tk()

#hotImage = PhotoImage(file="hot.png")
#hotLabel = Label(image=hotImage)
#hotLabel.pack()

scale = Scale(window,
              from_=100,
              to=0,
              length=600,
              orient=VERTICAL, # Orientation of scale
              font=("Consolas",20),
              tickinterval= 10, # Adds numeric indicators for value
              showvalue= 0, # Hide current value
              resolution= 5, # Increment of slider
              troughcolor= '#69EAFF',
              fg= '#FF1C00',
              bg= 'black'
              )
scale.set(((scale['from']-scale['to']/2+scale['to']))) # Set current value of slider

scale.pack()

#coldImage = PhotoImage(file="cold.png")
#coldLabel = Label(image=coldImage)
#coldLabel.pack()

button = Button(window,text='Submit',command=submit)
button.pack()

window.mainloop()