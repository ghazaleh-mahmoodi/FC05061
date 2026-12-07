import turtle
import random
import time

t = 0
dt = 0.1


ball = turtle.Turtle()
ball.shape('circle')
ball.color(random.random(),
        random.random(),
        random.random(),
        )
ball.penup()
ball.v = 10
ball.x = 0
ball.setx(ball.x)

for x in range(1, 300, 10):
    ball.setpos(x, x) 
    time.sleep(0.1)

turtle.mainloop()
