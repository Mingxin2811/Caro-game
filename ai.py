from config import *
from board import *
from utils import *

pruned_nodes = 0

# ================= EVALUATE =================
def evaluate(board):
    return score(board, AI) - score(board, HUMAN)


def evaluate_line(count, open_ends):
    if count >= 5:
        return 1000000

    if count == 4:
        if open_ends == 2:
            return 100000
        elif open_ends == 1:
            return 10000

    if count == 3:
        if open_ends == 2:
            return 10000   # 🔥 tăng mạnh để ưu tiên chặn
        elif open_ends == 1:
            return 500

    if count == 2:
        if open_ends == 2:
            return 100
        elif open_ends == 1:
            return 10

    return 0


def score(board, player):
    total = 0
    directions = [(0,1), (1,0), (1,1), (-1,1)]

    for i in range(ROWS):
        for j in range(COLS):
            if board[i][j] != player:
                continue

            for dx, dy in directions:
                count = 0
                x, y = i, j

                while 0 <= x < ROWS and 0 <= y < COLS and board[x][y] == player:
                    count += 1
                    x += dx
                    y += dy

                open_ends = 0

                # đầu trước
                px, py = i - dx, j - dy
                if 0 <= px < ROWS and 0 <= py < COLS and board[px][py] == EMPTY:
                    open_ends += 1

                # đầu sau
                if 0 <= x < ROWS and 0 <= y < COLS and board[x][y] == EMPTY:
                    open_ends += 1

                total += evaluate_line(count, open_ends)

    return total


# ================= THREAT DETECTION =================
def is_open_three_after_move(board, x, y, player):
    directions = [(0,1), (1,0), (1,1), (-1,1)]

    make_move(board, x, y, player)

    for dx, dy in directions:
        count = 1

        i = 1
        while True:
            nx, ny = x + dx*i, y + dy*i
            if 0 <= nx < ROWS and 0 <= ny < COLS and board[nx][ny] == player:
                count += 1
                i += 1
            else:
                break

        i = 1
        while True:
            nx, ny = x - dx*i, y - dy*i
            if 0 <= nx < ROWS and 0 <= ny < COLS and board[nx][ny] == player:
                count += 1
                i += 1
            else:
                break

        end1_x, end1_y = x + dx*count, y + dy*count
        end2_x, end2_y = x - dx*count, y - dy*count

        open_ends = 0

        if 0 <= end1_x < ROWS and 0 <= end1_y < COLS and board[end1_x][end1_y] == EMPTY:
            open_ends += 1
        if 0 <= end2_x < ROWS and 0 <= end2_y < COLS and board[end2_x][end2_y] == EMPTY:
            open_ends += 1

        if count >= 3 and open_ends == 2:
            undo_move(board, x, y)
            return True

    undo_move(board, x, y)
    return False


# ================= MINIMAX =================
def minimax(board, depth, alpha, beta, is_max):
    global pruned_nodes

    if check_win(board, AI):
        return 1000000
    if check_win(board, HUMAN):
        return -1000000
    if depth == 0 or is_full(board):
        return evaluate(board)

    moves = get_moves(board)

    if is_max:
        max_eval = -float('inf')
        for (x, y) in moves:
            make_move(board, x, y, AI)
            val = minimax(board, depth-1, alpha, beta, False)
            undo_move(board, x, y)

            max_eval = max(max_eval, val)
            alpha = max(alpha, val)

            if beta <= alpha:
                pruned_nodes += 1
                break

        return max_eval

    else:
        min_eval = float('inf')
        for (x, y) in moves:
            make_move(board, x, y, HUMAN)
            val = minimax(board, depth-1, alpha, beta, True)
            undo_move(board, x, y)

            min_eval = min(min_eval, val)
            beta = min(beta, val)

            if beta <= alpha:
                pruned_nodes += 1
                break

        return min_eval


# ================= BEST MOVE =================
def best_move(board):
    global pruned_nodes
    pruned_nodes = 0

    moves = get_moves(board)

    # 1. thắng ngay
    for (x, y) in moves:
        make_move(board, x, y, AI)
        if check_win(board, AI):
            undo_move(board, x, y)
            return (x, y), 9999999, 0
        undo_move(board, x, y)

    # 2. chặn thua ngay
    for (x, y) in moves:
        make_move(board, x, y, HUMAN)
        if check_win(board, HUMAN):
            undo_move(board, x, y)
            return (x, y), 9999998, 0
        undo_move(board, x, y)

    # 🔥 3. chặn open-three (FIX LỖI CỦA BẠN)
    for (x, y) in moves:
        if is_open_three_after_move(board, x, y, HUMAN):
            return (x, y), 8888888, 0

    # 4. minimax
    best_val = -float('inf')
    move_best = None

    for (x, y) in moves:
        make_move(board, x, y, AI)
        val = minimax(board, DEPTH, -float('inf'), float('inf'), False)
        undo_move(board, x, y)

        if val > best_val:
            best_val = val
            move_best = (x, y)

    return move_best, best_val, pruned_nodes