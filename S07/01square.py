import turtle
import time
import random

def square():
    for i in range(4):
        turtle.forward(100)
        turtle.right(90)

def pentagon():
    for i in range(5):
        turtle.forward(100)
        turtle.right(72)

def hexagon():
    for i in range(6):
        turtle.forward(100)
        turtle.right(60)

def polygon(n,l):
    for i in range(n):
        turtle.forward(l)
        turtle.right(360/n)

def flower(n,l,a):
    for i in range(int(360/a)):
        polygon(n,l)
        turtle.right(a)

turtle.tracer(0)
for i in range(28):
    turtle.penup()
    xr = random.randint(-300,300)
    yr = random.randint(-300,300)
    turtle.setpos(xr,yr)
    turtle.pendown()
    n = random.randint(3,7)
    l = random.randint(10,30)
    a = random.randint(5,20)
    flower(n, l, a)
turtle.update()
turtle.mainloop()