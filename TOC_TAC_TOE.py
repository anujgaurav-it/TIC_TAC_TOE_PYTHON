"""
TIC_TAC_TOE_v1.py
The code implements a classic tic-tac-toe game where:

-Players take turns placing X's and O's
-Input validation ensures valid moves
-Win conditions are checked after each move
-The game ends on win/tie/No result
Players can quit by entering 0
"""



import random

a = [[str(3 * r + c + 1) for c in range(3)] for r in range(3)]

import time

def delayed_print(text, delay=1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

##print(a)
def print_board():
    print('+---+---+---+')
    print('|',a[0][0],'|',a[0][1],'|',a[0][2],'|')
    print('+---+---+---+')
    print('|',a[1][0],'|',a[1][1],'|',a[1][2],'|')
    print('+---+---+---+')
    print('|',a[2][0],'|',a[2][1],'|',a[2][2],'|')
    print('+---+---+---+')

def X_move():
    print("Player X, enter your move (1-9): ",end = ' ')
    input_move = input()
    if input_move == '0':
        print("Game Exited , No Result")
        exit()
    if input_move == '1':
        if a[0][0] not in ['X','O']:
            a[0][0] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '2':
        if a[0][1] not in ['X','O']:
            a[0][1] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '3':
        if a[0][2] not in ['X','O']:
            a[0][2] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '4':
        if a[1][0] not in ['X','O']:
            a[1][0] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()     
    elif input_move == '5':
        if a[1][1] not in ['X','O']:
            a[1][1] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '6':
        if a[1][2] not in ['X','O']:
            a[1][2] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '7':
        if a[2][0] not in ['X','O']:
            a[2][0] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '8':
        if a[2][1] not in ['X','O']:
            a[2][1] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    elif input_move == '9':
        if a[2][2] not in ['X','O']:
            a[2][2] = 'X'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            X_move()
    else:
        print("Invalid move. Try again or Enter 0 to exit")
        X_move()
    
    Check_winner_X()

def O_move():
    print("Player O, enter your move (1-9): ",end = ' ')
    input_move = input()
    if input_move == '0':
        print("Game Exited, No Result")
        exit()  
    if input_move == '1':
        if a[0][0] not in ['X','O']:
            a[0][0] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '2':
        if a[0][1] not in ['X','O']:
            a[0][1] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '3':
        if a[0][2] not in ['X','O']:
            a[0][2] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '4':
        if a[1][0] not in ['X','O']:
            a[1][0] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()     
    elif input_move == '5':
        if a[1][1] not in ['X','O']:
            a[1][1] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '6':
        if a[1][2] not in ['X','O']:
            a[1][2] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '7':
        if a[2][0] not in ['X','O']:
            a[2][0] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '8':
        if a[2][1] not in ['X','O']:
            a[2][1] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    elif input_move == '9':
        if a[2][2] not in ['X','O']:
            a[2][2] = 'O'
        else:
            print("Invalid move. Try again or Enter 0 to exit")
            O_move()
    Check_winner_O()

def Check_winner_X():
    # Check rows and columns
    for i in range(3):
        if a[i][0] == a[i][1] == a[i][2]:
            print(f"Player {a[i][0]} wins!")
            print_board()
            delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
            exit()
        if a[0][i] == a[1][i] == a[2][i]:
            print(f"Player {a[0][i]} wins!")
            print_board()
            delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
            exit()
    # Check diagonals
    if a[0][0] == a[1][1] == a[2][2]:
        print(f"Player {a[0][0]} wins!")
        print_board()
        delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
        exit()
    if a[0][2] == a[1][1] == a[2][0]:
        print(f"Player {a[0][2]} wins!")
        print_board()
        delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
        exit()
    # Check for tie
    if a[0][0] in ['X','O'] and a[0][1] in ['X','O'] and a[0][2] in ['X','O'] and \
         a[1][0] in ['X','O'] and a[1][1] in ['X','O'] and a[1][2] in ['X','O'] and \
            a[2][0] in ['X','O'] and a[2][1] in ['X','O'] and a[2][2] in ['X','O']:
        print("Match Tie!")
        print_board()
        exit()
    print_board()
    O_move()

def Check_winner_O():
    # Check rows and columns
    for i in range(3):
        if a[i][0] == a[i][1] == a[i][2]:
            print(f"Player {a[i][0]} wins!")
            print_board()
            delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
            exit()
        if a[0][i] == a[1][i] == a[2][i]:
            print(f"Player {a[0][i]} wins!")
            print_board()
            delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
            exit()
    # Check diagonals
    if a[0][0] == a[1][1] == a[2][2]:
        print(f"Player {a[0][0]} wins!")
        print_board()
        delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
        exit()
    if a[0][2] == a[1][1] == a[2][0]:
        print(f"Player {a[0][2]} wins!")
        print_board()
        delayed_print("CONGRATULATIONS.... WINNER!!!", delay=0.2)
        exit()
    # Check for tie
    if a[0][0] in ['X','O'] and a[0][1] in ['X','O'] and a[0][2] in ['X','O'] and \
         a[1][0] in ['X','O'] and a[1][1] in ['X','O'] and a[1][2] in ['X','O'] and \
            a[2][0] in ['X','O'] and a[2][1] in ['X','O'] and a[2][2] in ['X','O']:
        print("Match Tie!")
        print_board()
        exit()
    print_board()
    X_move()

def random_move():
    move = random.choice([X_move, O_move])
    move()

print("Start Of Game")
print_board()
random_move()





