from turtle import Screen
from grid import Grid
from top_info import Info
from player_move import Player
from reset_button import Reset




#setup screen
screen = Screen()
screen.setup(width=600, height=700)
screen.bgcolor("black")
screen.title("Tic Tac Toe GAME")
screen.tracer(0)
screen.setworldcoordinates(0,0,600,700)

#setup grid
grid = Grid()
grid.create_grid()



#setup info bar:


reset = Reset()

player = Player()

reset.reset_button()
reset.write_text()
screen.onscreenclick(player.handle_click)
screen.update()
screen.mainloop()

