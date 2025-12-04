import numpy as np

board = np.zeros([3, 3], int)

def print_board(b):
    symbols = {0: " ", 1: "X", -1: "O"}
    for i in range(3):
        row = " | ".join(symbols[val] for val in b[i])
        print(" " + row)
        if i < 2:
            print("---+---+---")
    print()

def check_winner(b):
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"
    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"
    if not 0 in b:
        return "DRAW"
    return None

current = 1

print("Welcome to tic tac toe!!!!")
print_board(board)

while True:
    player = "X" if current == 1 else "O"
    
    try:
        row = int(input(f"{player} Enter row you want to select (0,1,2): "))
        col = int(input(f"{player} Enter column you want to select (0,1,2): "))
        
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid input - must be between 0-2")
            continue
        
        if board[row, col] != 0:
            print("Cell is already taken")
            continue
            
    except ValueError:
        print("Please provide a number between 0-2")
        continue
    
    board[row, col] = current
    print_board(board)
    result = check_winner(board)

    if result is not None:
        if result == "DRAW":
            print("Oh, it's a draw!")
        else:
            print(f"{result} wins!")
        break
    
    current = -current  # Simpler toggle between 1 and -1