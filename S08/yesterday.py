import turtle
import random
import time

def polygon(n,l):
    for i in range(n):
        turtle.forward(l)
        turtle.right(360/n)

def flower(n,l,a):
    for i in range(int(360/a)):
        polygon(n,l)
        turtle.right(a)

def sign(n):
    if n < 0:
        return -1
    else:
        return 1
def garden(c,d):
    random.seed(0)
    for i in range(c):
        x = random.randint(-300,300)
        y = random.randint(-300,300)
        turtle.penup()
        xs = sign(x)
        ys = sign(y)
        v = 10
        turtle.setpos(x+ xs*d*v,y+ ys*d*v)
        turtle.pendown()
        n = random.randint(3,7)
        l = random.randint(10,40)
        a = random.randint(10,25)
        turtle.pencolor(
            random.random(),
            random.random(),
            random.random())
        turtle.right(d)
        flower(n,l,a)


turtle.tracer(0)
for i in range(365):
    garden(20,i)
    turtle.update()
    time.sleep(0.1)
    turtle.clear()

turtle.mainloop()