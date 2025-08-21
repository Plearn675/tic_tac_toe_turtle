from turtle import Turtle

class Reset:

    def __init__(self):
        #button setup
        self.reset_turtle = Turtle()
        self.reset_turtle.hideturtle()
        self.reset_turtle.pencolor("white")
        self.reset_turtle.width(2)
        self.reset_turtle.penup()


    def reset_button(self):
        # horizontal
        self.reset_turtle.goto(500, 640)
        self.reset_turtle.pendown()
        self.reset_turtle.forward(distance=80)
        self.reset_turtle.setheading(90)
        self.reset_turtle.forward(distance=40)
        self.reset_turtle.setheading(180)
        self.reset_turtle.forward(distance=80)
        self.reset_turtle.setheading(270)
        self.reset_turtle.forward(distance=40)

    def write_text(self):
        self.reset_turtle.penup()
        self.reset_turtle.goto(540, 650)
        self.reset_turtle.write("RESET", align="center", font=("Arial", 16, "bold"))

