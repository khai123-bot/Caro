from core.constants import *

def evaluate_board(board):

    if board.check_winner(AI):
        return 100000

    if board.check_winner(HUMAN):
        return -100000

    score = 0

    directions = [
        (0,1),
        (1,0),
        (1,1),
        (1,-1)
    ]

    for r in range(board.size):
        for c in range(board.size):

            for dr, dc in directions:

                ai_count = 0
                human_count = 0

                for k in range(4):

                    nr = r + dr*k
                    nc = c + dc*k

                    if 0 <= nr < board.size and 0 <= nc < board.size:

                        if board.grid[nr][nc] == AI:
                            ai_count += 1

                        elif board.grid[nr][nc] == HUMAN:
                            human_count += 1

                if ai_count > 0 and human_count == 0:

                    if ai_count == 3:
                        score += 1000

                    elif ai_count == 2:
                        score += 100

                    elif ai_count == 1:
                        score += 10

                elif human_count > 0 and ai_count == 0:

                    if human_count == 3:
                        score -= 1000

                    elif human_count == 2:
                        score -= 100

                    elif human_count == 1:
                        score -= 10

    return score