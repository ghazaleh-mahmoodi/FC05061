import turtle
import random
import math

def check_food():
    if hit(snake, food):
        score = score + 1    

def go_left():
    x = snake.xcor()
    snake.setx(x-20)
    check_food()
    turtle.update()

def go_right():
    x = snake.xcor()
    snake.setx(x+20)
    check_food()
    turtle.update()

def go_up():
    y = snake.ycor()
    snake.sety(y+20)
    check_food()
    turtle.update()

def go_down():
    y = snake.ycor()
    snake.sety(y-20)
    check_food()
    turtle.update()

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
    return s

def make_food():
    f = turtle.Turtle()
    f.shape('circle')
    f.color('green')
    f.setpos(random.randint(-290,290), random.randint(-290,290))
    return f

def hit(t1, t2):
    x1,y1 = t1.pos()
    x2,y2 = t2.pos()
    return math.fabs(x1-x2) < 5 and math.fabs(y1-y2) < 5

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
score = 0
score_pen.clear()
score_pen.write(f"Score: {score}" , align="left", font=("Arial", 16, "normal"))
turtle.update()
turtle.mainloop()