import turtle
import time
import random
import math


def paddle_left():
    paddle.backward(30)

def paddle_right():
    paddle.forward(30)

def init():
    turtle.tracer(0)
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.onkey(paddle_left, "Left")
    screen.onkey(paddle_right, "Right")
    screen.listen()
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
    if t.xcor() > 400 or t.xcor() < -400:
        t.dx = -t.dx
    
def hit(t1, t2):
    x1,y1 = t1.pos()
    x2,y2 = t2.pos()
    return math.fabs(x1-x2) < 30  and math.fabs(y1-y2) < 10

def make_pen():
    p = turtle.Turtle()
    p.penup()
    p.setpos(370,-250)
    p.pencolor('red')
    p.hideturtle()
    return p

init()
blocks = make_blocks(7,5)
ball = make_ball()
paddle = make_paddle()
score_pen = make_pen()
score = 0

while True:
    bx,by = ball.pos()
    ball.setpos(bx + ball.dx, by + ball.dy)
    if hit_side_wall(ball):
        ball.dx = - ball.dx

    if hit(ball, paddle):
        if ball.dy < 0:
            ball.dy = - ball.dy

    for bl in blocks:
        if hit(bl, ball):
            score = score + 1
            ball.dy = - ball.dy
            bl.setpos(10000,10000)

    if ball.ycor() < -350:
        ball.setpos(0,0)

    score_pen.clear()
    score_pen.write(f"Score: {score}" , align="left", font=("Arial", 16, "normal"))

    turtle.update()
    time.sleep(0.02)






