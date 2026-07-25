import random
from turtle import Turtle, Screen

race_on = False
screen = Screen()
screen.setup(width= 500, height= 400)
user_bet = screen.textinput(title= "Make your bet", prompt= "Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

turtles = []
start_y = -125
spacing = 50

for i, color in enumerate(colors):
    turtle = Turtle(shape= "turtle")
    turtle.color(color)
    turtle.penup()
    turtle.goto(x = -250, y= start_y + i * spacing)
    turtles.append(turtle)

if user_bet:
    race_on =  True

while race_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
            race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)


screen.exitonclick()