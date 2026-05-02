from config import *

def has_neighbor(board, x, y):
    for i in range(max(0, x-1), min(ROWS, x+2)):
        for j in range(max(0, y-1), min(COLS, y+2)):
            if board[i][j] != EMPTY:
                return True
    return False

def get_moves(board):
    moves = []

    for i in range(ROWS):
        for j in range(COLS):
            if board[i][j] == EMPTY and has_neighbor(board, i, j):
                score = 0

                # ưu tiên gần trung tâm
                score -= abs(i - ROWS//2) + abs(j - COLS//2)

                moves.append(((i, j), score))

    if not moves:
        return [(ROWS//2, COLS//2)]

    # sort theo score
    moves.sort(key=lambda x: x[1], reverse=True)

    return [m[0] for m in moves]