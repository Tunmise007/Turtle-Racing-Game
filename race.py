import random
from turtle import Turtle, Screen

race_on = False
screen = Screen()
screen.setup(width= 500, height= 400)
user_bet = screen.textinput(title= "Make your bet", prompt= "Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

writer = Turtle()
writer.hideturtle()
writer.penup()
writer.goto(0, 160)

turtles = []
start_y = -125
spacing = 50

# add finish line to race
finish = Turtle()
finish.hideturtle()
finish.penup()
finish.goto(230, 150)
finish.right(90)


for _ in range(15):
    finish.pendown()
    finish.forward(10)
    finish.penup()
    finish.forward(10)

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
            if winning_color == user_bet.lower():
                writer.write(
                    f"You won! {winning_color.title()} turtle wins!",
                    align="center",
                    font=("Arial", 16, "bold")
                )
            else:
                writer.write(
                    f"You lost! {winning_color.title()} turtle wins!",
                    align="center",
                    font=("Arial", 16, "bold")
                )

        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)





screen.exitonclick()