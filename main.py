from turtle import Turtle, Screen
from random import choice

# Set up screen
screen = Screen()
screen.colormode(255)
screen.bgcolor("white")
screen.screensize(600, 600)  # Optional: ensure enough space

# Create turtle
tim = Turtle()
tim.hideturtle()  # Hide turtle for cleaner look
tim.penup()  # Don't draw lines between dots

# Move to starting position (bottom-left)
tim.setheading(220)
tim.forward(300)  # Adjust if needed
tim.setheading(0)


def random_color():
    return (choice(range(256)), choice(range(256)), choice(range(256)))


# Draw 10 rows
for row in range(10):
    # Draw 10 dots in the current row
    for col in range(10):
        tim.dot(20, random_color())
        tim.forward(50)

    # Move to next row
    tim.setheading(90)  # Face up
    tim.forward(50)  # Move up one row
    tim.setheading(180)  # Face left
    tim.forward(500)  # Go back to start of row
    tim.setheading(0)  # Face right again

screen.exitonclick()