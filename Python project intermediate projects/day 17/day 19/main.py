import turtle as t
import random

tim = t.Turtle()

colours = ["red","blue","green","purple"]
directions = [0,90,180,270]
tim.pensize(15)
tim.speed("fastest")


for shape_side_n in range(2000):
        tim.color(random.choice(colours))
        tim.forward(30)
        tim.setheading(random.choice(directions))

0










