round = 1

games = [["","",""],["","",""],["","",""]]


win_con = False

while True:
    player = round % 2

    free_counter = 0

    free_spots_left = {}

    end_count = 0
    for i in range(0,3):
        line_count = 0
        for j in range(0,3):

            if games[i][j] == "":
                free_spots_left[free_counter] = (i,j)
                free_counter+=1


            print(f"{games[i][j]}",end='')
            if line_count ==2:
                if end_count == 2:
                    continue
                print('\n---------',end="")

            else:
                print(" | ",end='')
                line_count+=1

        end_count += 1
        print()





    if ((games[0][0] == 'X') and (games[1][1] == 'X') and (games[2][2]  == 'X')) or ((games[0][0] == 'O') and (games[1][1] == 'O') and (games[2][2]  == 'O')):
        win_con = True



    for i in games:

        if win_con :
            break

        row_win_x = 0
        row_win_y = 0

        for k in i:

            if k == "X":

                row_win_x +=1
            if k == "0":
                row_win_y +=1

            if (row_win_x == 3) or ( row_win_y == 3):
                win_con =True
                break

        for i in games:

            if win_con:
                break

            row_win_x = 0
            row_win_y = 0

            for k in i:

                if k == "X":
                    row_win_x += 1
                if k == "0":
                    row_win_y += 1

                if (row_win_x == 3) or (row_win_y == 3):
                    win_con = True
                    break

    for a in range(0,3):

        if win_con:
            break

        col_win_x = 0
        col_win_y = 0

        for b in range(0,3):

            if games[b][a] == "X":
                col_win_x += 1
            if games[b][a] == "0":
                col_win_y += 1

            if (col_win_x == 3) or (col_win_y == 3):
                win_con = True
                break

    if win_con:
        print(f"Player {(round+1)%2} has won")
        break

    print(f"\n\nThe free spots left are in positions:- ")

    for spot in free_spots_left:
        print(f"{spot}.     {free_spots_left[spot]}")


    while True:

        try:


            user_choice = input(f"\nPick a position player{player}:")
            chosen_position = free_spots_left[int(user_choice)]
            chosen_position_a =chosen_position[0]
            chosen_position_b = chosen_position[1]
            break

        except Exception:

            print("Position Invalid ..... Try again")


    if player == 1:
        games[chosen_position_a][chosen_position_b] = "X"
    elif player == 0:
        games[chosen_position_a][chosen_position_b] = "O"

    round+=1