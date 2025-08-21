from turtle import Turtle

class Grid:

    def __init__(self):
        #grid_setup
        self.grid_turtle = Turtle()
        self.grid_turtle.hideturtle()
        self.grid_turtle.pencolor("white")
        self.grid_turtle.width(4)


    def create_grid(self):
        # horizontal
        for y in [200, 400]:
            self.grid_turtle.penup()
            self.grid_turtle.goto(0, y)
            self.grid_turtle.pendown()
            self.grid_turtle.goto(600, y)

        # vertical
        for x in [200, 400]:
            self.grid_turtle.penup()
            self.grid_turtle.goto(x, 0)
            self.grid_turtle.pendown()
            self.grid_turtle.goto(x, 600)
            print("linha1")