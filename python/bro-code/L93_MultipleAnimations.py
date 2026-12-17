from tkinter import *
import time
from ClassBall import *

window = Tk()

WIDTH = 500
HEIGHT = 500

canvas = Canvas(window,width=WIDTH,height=HEIGHT,bg="black")
canvas.pack()

volley_ball = Ball(canvas,0,0,100,1.25,0.75,"white")
tennis_ball = Ball(canvas,0,0,50,4.25,2.75,"lime")
basket_ball = Ball(canvas,0,0,125,8.25,6.75,"orange")

while True:
    volley_ball.move()
    tennis_ball.move()
    basket_ball.move()
    window.update()
    time.sleep(0.01)

window.mainloop()