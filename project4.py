import turtle
import random

screen = turtle.Screen()
screen.setup(600, 400)
screen.title("Sprite Movement")

sprite = turtle.Turtle()
sprite.shape("turtle")
sprite.color("blue")
sprite.penup()

def check_boundary():
    if abs(sprite.xcor()) >= 280 or abs(sprite.ycor()) >= 180:
        sprite.color(random.choice(["red", "green", "yellow", "purple"]))
        sprite.goto(0, 0)

def up():
    sprite.sety(sprite.ycor() + 20)
    check_boundary()

def down():
    sprite.sety(sprite.ycor() - 20)
    check_boundary()

def left():
    sprite.setx(sprite.xcor() - 20)
    check_boundary()

def right():
    sprite.setx(sprite.xcor() + 20)
    check_boundary()

screen.listen()
screen.onkey(up, "Up")
screen.onkey(down, "Down")
screen.onkey(left, "Left")
screen.onkey(right, "Right")

screen.mainloop()
