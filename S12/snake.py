import turtle
import random
import math
import time

def check_food():
    global score
    if hit(snake, food):
        score = score + 1
        food_repos(food)
        tail_append()

    score_pen.clear()
    score_pen.write(f"Score: {score}" , align="left", font=("Arial", 16, "normal"))

def tail_append():
    t = turtle.Turtle()
    t.shape('square')
    t.color('blue')
    t.penup()
    t.setpos(snake.pos())
    tail.append(t)

def go_left():
    snake.dx = -20
    snake.dy = 0

def go_right():
    snake.dx = 20
    snake.dy = 0

def go_up():
    snake.dx = 0
    snake.dy = 20

def go_down():
    snake.dx = 0
    snake.dy = -20

def init():
    turtle.tracer(0)
    sc = turtle.Screen()
    sc.bgcolor('black')
    sc.onkey(go_left, "Left")
    sc.onkey(go_right, "Right")
    sc.onkey(go_up, "Up")
    sc.onkey(go_down, "Down")
    sc.listen()

def make_cage():
    turtle.penup()
    turtle.setpos(-300,300)
    turtle.pensize(2)
    turtle.pendown()
    turtle.pencolor('yellow')
    turtle.hideturtle()
    for i in range(4):
        turtle.forward(600)
        turtle.right(90)

def make_snake():
    s = turtle.Turtle()
    s.shape('square')
    s.color('red')
    s.penup()
    s.dx = 0
    s.dy = 0
    return s

def food_repos(f):
    f.setpos(random.randint(-290,290), random.randint(-290,290))

def make_food():
    f = turtle.Turtle()
    f.penup()
    f.shape('circle')
    f.color('green')
    food_repos(f)
    return f

def hit(t1, t2):
    x1,y1 = t1.pos()
    x2,y2 = t2.pos()
    return math.fabs(x1-x2) < 15 and math.fabs(y1-y2) < 15

def make_pen():
    p = turtle.Turtle()
    p.penup()
    p.setpos(370,-250)
    p.pencolor('red')
    p.hideturtle()
    return p


init()
make_cage()
snake = make_snake()
food = make_food()
score_pen = make_pen()
tail = []
score = 0

while True:
    x,y = snake.pos()
    snake.setpos(x + snake.dx, y + snake.dy)
    if len(tail) > 0:
        tail[0].setpos(snake.pos())
    for i in range(len(tail)-1,0,-1):
        tail[i].setpos(tail[i-1].pos())

    check_food()
    turtle.update()
    time.sleep(0.1)


turtle.update()
turtle.mainloop()