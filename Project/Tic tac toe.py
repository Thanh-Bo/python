import random 
def print_board(board) : 
    for row in board : 
        print(" | ".join(row))
        print("_" * 9)
 
def check_winner(board, player) : 
    for row in board : 
        if all (cell == player for cell in row ) :  ###
            return True
    for col in range(3) : 
       if all (board[row][col] == player for row in range(3) ) :
           return True 
    if all (board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3))  : 
        return True 
def check_draw(board) : ##############
    return all (cell != " " for row in board for cell in row) 
def AI_move(board) : 
    ## check AI win
    for row in range(3) : 
        for col in range(3) : 
            if board[row][col] == " " : 
                board[row][col] = "O"
                if check_winner(board , "O") : 
                    board[row][col] = " " 
                    return (row , col)
                board[row][col] = " "
    for row in range(3) : 
        for col in range(3) : 
            if board[row][col] == " " : 
                board[row][col] = "X" 
                if check_winner(board , "X") : 
                    board[row][col] = " " 
                    return (row , col )
                board[row][col] = " "
    empty_cells = [(row , col) for row in range(3) for col in range(3) \
                  if board[row][col] == " "] 
    return random.choice(empty_cells)

def tic_tac_toe() : 
    board = [[" " for row in range(3)]for col in range(3)]
    current_player = "X" 
    while True : 
        print_board(board)
    
        if current_player == "X" : 
            try : 
                print(f"Turn {current_player}") 
                row = int(input("Enter your row (1 - 3) : ") ) - 1
                col = int(input("Enter your col (1 - 3) : ")) - 1
            except ValueError : 
                print("Please enter valid number between (1 - 3)")
                continue #############
            if row not in range(3) or col not in range(3) : 
                print("Please enter valid position within the board")
                continue
            if board[row][col] != " " : 
                print("The cell is already taken . Choose another one")
                continue
            board[row][col] =  current_player 
            if check_winner(board , current_player) : 
                print(f"{current_player} wins !")
                break
            if check_draw(board) : 
                print(f"It's a draw!")
                break
            current_player = "O"
        else : 
            print("AI turn!")
            move = AI_move(board)
            row , col = move 
            board[row][col] = current_player
            if check_winner(board, current_player) :
                print_board(board) 
                print("AI win!")
                break
            if check_draw (board) : 
                print_board(board)
                print("It's a draw!")
                break
            current_player = "X"
tic_tac_toe()