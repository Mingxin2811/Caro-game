import pygame
import time
import threading
from config import *
from board import *
from ai import best_move

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Caro AI")

font = pygame.font.SysFont("arial", 32)
small_font = pygame.font.SysFont("arial", 24)

# màu sắc
WOOD_COLOR = (222, 184, 135)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
WHITE = (255, 255, 255)
BUTTON_COLOR = (50, 150, 50)

board = create_board()

ai_thinking = False
ai_result = None
game_over = False
result_text = ""


def draw_board():
    screen.fill(WOOD_COLOR)

    # vẽ lưới
    for i in range(ROWS):
        pygame.draw.line(screen, BLACK, (0, i*CELL_SIZE), (WIDTH, i*CELL_SIZE))
        pygame.draw.line(screen, BLACK, (i*CELL_SIZE, 0), (i*CELL_SIZE, HEIGHT))

    # vẽ X O
    for i in range(ROWS):
        for j in range(COLS):
            x = j * CELL_SIZE
            y = i * CELL_SIZE

            if board[i][j] == AI:
                # vẽ X
                pygame.draw.line(screen, RED, (x+5, y+5), (x+CELL_SIZE-5, y+CELL_SIZE-5), 3)
                pygame.draw.line(screen, RED, (x+CELL_SIZE-5, y+5), (x+5, y+CELL_SIZE-5), 3)

            elif board[i][j] == HUMAN:
                # vẽ O
                pygame.draw.circle(screen, BLUE,
                    (x+CELL_SIZE//2, y+CELL_SIZE//2),
                    CELL_SIZE//2 - 5, 3)


def draw_game_over():
    # overlay mờ
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # text kết quả
    text = font.render(result_text, True, WHITE)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 60))

    # nút chơi lại
    button_rect = pygame.Rect(WIDTH//2 - 80, HEIGHT//2, 160, 50)
    pygame.draw.rect(screen, BUTTON_COLOR, button_rect)

    btn_text = small_font.render("PLAY AGAIN", True, WHITE)
    screen.blit(btn_text,
        (button_rect.x + button_rect.width//2 - btn_text.get_width()//2,
         button_rect.y + button_rect.height//2 - btn_text.get_height()//2))

    return button_rect


def ai_move_job():
    global ai_result, ai_thinking
    start = time.time()
    move, val, pruned = best_move(board)
    end = time.time()

    ai_result = (move, val, pruned, end - start)
    ai_thinking = False


running = True

while running:
    draw_board()

    button_rect = None
    if game_over:
        button_rect = draw_game_over()

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # nếu game over → chỉ cho click nút chơi lại
        if game_over:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect and button_rect.collidepoint(event.pos):
                    board = create_board()
                    game_over = False
                    result_text = ""
            continue

        # chơi bình thường
        if event.type == pygame.MOUSEBUTTONDOWN and not ai_thinking:
            x, y = pygame.mouse.get_pos()
            row = y // CELL_SIZE
            col = x // CELL_SIZE

            if is_valid_move(board, row, col):
                make_move(board, row, col, HUMAN)

                if check_win(board, HUMAN):
                    result_text = "YOU WIN"
                    game_over = True
                    continue

                ai_thinking = True
                threading.Thread(target=ai_move_job).start()

    # xử lý AI
    if not ai_thinking and ai_result and not game_over:
        move, val, pruned, t = ai_result

        if move:
            make_move(board, move[0], move[1], AI)

        print("AI move:", move)
        print("Value:", val)
        print("Time:", t)
        print("Pruned:", pruned)

        if check_win(board, AI):
            result_text = "YOU LOSE"
            game_over = True

        ai_result = None

pygame.quit()