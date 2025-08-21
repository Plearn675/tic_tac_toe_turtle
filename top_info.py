from turtle import Screen, Turtle



class Info:

    def __init__(self):
        self.info_turtle = Turtle()
        self.info_turtle.hideturtle()
        self.info_turtle.penup()
        self.info_turtle.color("white")


    def draw_info(self, score_x, score_o):
        self.info_turtle.clear()
        self.info_turtle.goto(10, 650)
        self.info_turtle.write(f"Player X: {score_x}    Player O: {score_o}", font=("Arial", 18, "normal"))

#    def reset_button(self):





