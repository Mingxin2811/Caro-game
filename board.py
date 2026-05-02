from config import *

def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]

def is_valid_move(board, x, y):
    return board[x][y] == EMPTY

def make_move(board, x, y, player):
    board[x][y] = player

def undo_move(board, x, y):
    board[x][y] = EMPTY

def check_win(board, player):
    for i in range(ROWS):
        for j in range(COLS):

            # ngang
            if j + 4 < COLS and all(board[i][j+k] == player for k in range(5)):
                return True

            # dọc
            if i + 4 < ROWS and all(board[i+k][j] == player for k in range(5)):
                return True

            # chéo \
            if i + 4 < ROWS and j + 4 < COLS and all(board[i+k][j+k] == player for k in range(5)):
                return True

            # chéo /
            if i - 4 >= 0 and j + 4 < COLS and all(board[i-k][j+k] == player for k in range(5)):
                return True

    return False

def is_full(board):
    return all(board[i][j] != EMPTY for i in range(ROWS) for j in range(COLS))