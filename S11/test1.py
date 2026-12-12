import turtle
import time
import random

def init():
    turtle.tracer(0)

def make_ball():
    b = turtle.Turtle()
    b.penup()
    b.shape('circle')
    b.color('green')
    b.shapesize(2)
    b.dx = 5
    b.dy = -5
    return b

def make_blocks(cols, rows): # 5 , 7
    bls = []
    xstart = -350
    ystart = 300
    for row in range(rows):
        for col in range(cols):
            bl = turtle.Turtle()
            bl.shape('square')
            bl.shapesize(stretch_wid=1, stretch_len=5)
            bl.color(random.random(),random.random(),random.random())
            bl.penup()
            bl.setpos(xstart, ystart)
            xstart = xstart + 120
            bls.append(bl)
        ystart = ystart - 40
        xstart = -350

    return bls

def make_paddle():
    pd = turtle.Turtle()
    pd.shape('square')
    pd.shapesize(stretch_wid=1, stretch_len=5)
    pd.color(random.random(),random.random(),random.random())
    pd.penup()
    pd.setpos(0,-300)
    return pd

def hit_side_wall(t):
    return False

def hit_paddle(b,p):
    return False

def dist(t1, t2):
    x1,y1 = t1.pos()
    x2,y2 = t2.pos()
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

init()
blocks = make_blocks(7,5)
ball = make_ball()
paddle = make_paddle()

while True:
    bx,by = ball.pos()
    ball.setpos(bx + ball.dx, by + ball.dy)
    if hit_side_wall(ball):
        ball.dx = - ball.dx

    if hit_paddle(ball, paddle):
        ball.dy = - ball.dy

    for bl in blocks:
        if dist(bl, ball) < 20:
            ball.dy = - ball.dy
            bl.setpos(10000,10000)

    turtle.update()
    time.sleep(0.1)






