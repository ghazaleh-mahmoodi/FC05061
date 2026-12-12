import turtle
import time
import math
turtle.tracer(0)
b = turtle.Turtle()
b.shape('circle')
b.penup()
v = 250 #p/s
theta=math.pi/6
g = -9.8
b.x0=-200
b.y0=-200
dt=0.01
b.setpos(b.x0,b.y0)
t = 0
b.vx = v * math.cos(theta)
b.vy = v * math.sin(theta)
b.dx = b.vx * dt
b.dy = b.vy * dt
while t < 100:
    t = t + dt
    x,y = b.pos()
    if x > 300 or x < -300:
        b.dx = -b.dx
    if y > 300 or y < -300:
        b.dy = -b.dy
    b.setpos(x+b.dx,y+b.dy)
    turtle.update()
    time.sleep(dt)

turtle.mainloop()
