import turtle
import time
import math
turtle.tracer(0)
b = turtle.Turtle()
b.shape('circle')
b.penup()
v = 200 #p/s
theta=math.pi/6
g = 0
x0=-200
y0=-200
dt=0.01
b.setpos(x0,y0)
t = 0
vx = v * math.cos(theta)
vy0 = v * math.sin(theta)
while t < 100:
    t = t + dt
    x = x0 + vx * t
    y = 0.5 * g * t*t + vy0*t + y0
    b.setpos(x,y)
    turtle.update()
    time.sleep(dt)

turtle.mainloop()
