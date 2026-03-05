import random
import turtle
from turtle import Turtle, Screen

# tim = Turtle()
screen = Screen()

# Etch a sketch app

# def move_foward():
#     tim.forward(10)
#
# def move_backwards():
#     tim.backward(10)
#
# def turn_left():
#     new_heading = tim.heading() + 10
#     tim.setheading(new_heading)
#
# def turn_right():
#     new_heading = tim.heading() - 10
#     tim.setheading(new_heading)
#
# def clear():
#     tim.clear()
#     tim.penup()
#     tim.home()
#     tim.pendown()
#
# screen.listen()
# screen.onkey(move_foward, "w")
# screen.onkey(move_backwards, "s")
# screen.onkey(turn_left, "a")
# screen.onkey(turn_right, "d")
# screen.onkey(clear, "c")
# screen.exitonclick()

# Turtle race
screen.setup(width=500, height=400)
race_on = False
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win?")
colours = ["red", "blue", "green", "purple", "black"]
y_positions = [-60, -30, 0, 30, 60]
all_turtle = []

if user_bet:
    race_on = True
    user_bet = user_bet.lower()

for turtle_index in range(5):
    tim = Turtle(shape="turtle")
    tim.penup()
    tim.color(colours[turtle_index])
    tim.goto(x=-230, y=y_positions[turtle_index])
    all_turtle.append(tim)  

while race_on:
    for turtle in all_turtle:
        if turtle.xcor() > 230:
            race_on = False
            winning_color = turtle.pencolor()

            if winning_color == user_bet:
                print("You've won!!!")
            else:
                print(f"You lost! The winner was {winning_color} ")

        distance = random.randint(0, 10)
        turtle.forward(distance)

screen.exitonclick()