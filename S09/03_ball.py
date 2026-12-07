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
v = 100
ball.x = 10
ball.setx(ball.x)

while t < 10:
    t +=dt
    ball.dx = v*dt
    # x = ball.xcor()
    # x = x + ball.dx
    # ball.setx(x)

    ball.x = ball.x + ball.dx
    ball.setx(ball.x)
    time.sleep(dt)

turtle.mainloop()
