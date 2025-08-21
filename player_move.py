from turtle import Turtle, Screen
from top_info import Info



class Player:

    def __init__(self):
        self.game_on = True
        self.current_player = "X"
        self.symbol_turtle = Turtle()
        self.symbol_turtle.hideturtle()
        self.winner_turtle = Turtle()
        self.winner_turtle.color("red")
        self.winner_turtle.width(8)
        self.winner_turtle.hideturtle()
        self.screen = Screen()
        self.board = [
        [None, None, None],
        [None, None, None],
        [None, None, None]
    ]

        #player score:
        self.score_x = 0
        self.score_o = 0
        self.info = Info()
        self.info.draw_info(score_x=self.score_x, score_o=self.score_o)



    # draw symbol
    def draw_symbol(self, x, y, symbol):
        self.symbol_turtle.penup()
        self.symbol_turtle.goto(x, y - 40)
        self.symbol_turtle.color("white")
        self.symbol_turtle.write(symbol, align="center", font=("Arial", 60, "bold"))
        self.screen.update()


    def handle_click(self, x, y):

        if (500 <= x <= 590 and 640 <= y <= 680):
            print ("RESET ON")
            self.game_on = True
            self.symbol_turtle.clear()
            self.winner_turtle.clear()
            self.board = [
                [None, None, None],
                [None, None, None],
                [None, None, None]
            ]


        if not self.game_on:
            return

        if not (0 <= x <= 600 and 0 <= y <= 600):
            return

        col = int(x / 200)
        row = int(y / 200)

        if self.board[row][col] is not None:
            return

        self.board[row][col] = self.current_player
        center_x = col * 200 + 100
        center_y = row * 200 + 100
        self.draw_symbol(center_x, center_y, self.current_player)

        self.symbol_turtle.hideturtle()

        ### check winner
        self.check_winner()
        self.current_player = "0" if self.current_player == "X" else "X"
        self.screen.update()

    def check_winner(self):
        #horizontal
        for row in range(3):
            if self.board[row][0] == self.board[row][1] == self.board[row][2] and self.board[row][0] is not None:
                x = row * 200 + 100
                self.winner_turtle.penup()
                self.winner_turtle.goto(50, x)
                self.winner_turtle.pendown()
                self.winner_turtle.goto(550,x)
                self.winner_turtle.penup()
                self.winner_turtle.hideturtle()
                self.game_on = False
                if self.board[row][0] == "X":
                    print("X won")
                    self.score_x += 1
                    self.info.draw_info(score_x=self.score_x, score_o=self.score_o)
                else:
                    print("O won")
                    self.score_o += 1
                    self.info.draw_info(score_x=self.score_x, score_o=self.score_o)

#vertical
        for column in range(3):
            if self.board[0][column] == self.board[1][column] == self.board[2][column] and self.board[0][column] is not None:
                y = column * 200 + 100
                self.winner_turtle.penup()
                self.winner_turtle.goto(y, 50)
                self.winner_turtle.pendown()
                self.winner_turtle.goto(y,550)
                self.winner_turtle.penup()
                self.winner_turtle.hideturtle()
                self.game_on = False
                if self.board[0][column] == "X":
                    print("X won")
                    self.score_x += 1
                    self.info.draw_info(score_x=self.score_x, score_o=self.score_o)
                else:
                    print("O won")
                    self.score_o += 1
                    self.info.draw_info(score_x=self.score_x, score_o=self.score_o)

#diagonal

        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] is not None:
            self.winner_turtle.penup()
            self.winner_turtle.goto(50, 50)
            self.winner_turtle.pendown()
            self.winner_turtle.goto(550,550)
            self.winner_turtle.penup()
            self.winner_turtle.hideturtle()
            self.game_on = False
            if self.board[0][0] == "X":
                print("X won")
                self.score_x += 1
                self.info.draw_info(score_x=self.score_x, score_o=self.score_o)
            else:
                print("O won")
                self.score_o += 1
                self.info.draw_info(score_x=self.score_x, score_o=self.score_o)

        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] is not None:
            self.winner_turtle.penup()
            self.winner_turtle.goto(50, 550)
            self.winner_turtle.pendown()
            self.winner_turtle.goto(550,50)
            self.winner_turtle.penup()
            self.winner_turtle.hideturtle()
            self.game_on = False
            if self.board[0][2] == "X":
                print("X won")
                self.score_x += 1
                self.info.draw_info(score_x=self.score_x, score_o=self.score_o)
            else:
                print("O won")
                self.score_o += 1
                self.info.draw_info(score_x=self.score_x, score_o=self.score_o)

