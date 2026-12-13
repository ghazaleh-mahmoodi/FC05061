import turtle

def hit_left():
    print("left")

safhenamayesh = turtle.Screen()
safhenamayesh.onkey(hit_left, "A")

safhenamayesh.listen()
safhenamayesh.mainloop()