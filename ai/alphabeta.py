from core.constants import *
from ai.evaluation import evaluate_board
from ai.move_generator import generate_moves

nodes_expanded = 0

def alpha_beta(board, depth, alpha, beta, maximizing_player):

    global nodes_expanded
    nodes_expanded += 1

    if (depth == 0 or
        board.check_winner(AI) or
        board.check_winner(HUMAN) or
        board.is_full()
    ):
        return evaluate_board(board), None

    best_move = None

    if maximizing_player:

        max_eval = MIN_SCORE

        for move in generate_moves(board):

            row, col = move

            board.make_move(row, col, AI)

            eval_score, _ = alpha_beta(
                board,
                depth - 1,
                alpha,
                beta,
                False
            )

            board.undo_move(row, col)

            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move

            alpha = max(alpha, eval_score)

            if beta <= alpha:
                break

        return max_eval, best_move

    else:

        min_eval = MAX_SCORE

        for move in generate_moves(board):

            row, col = move

            board.make_move(row, col, HUMAN)

            eval_score, _ = alpha_beta(
                board,
                depth - 1,
                alpha,
                beta,
                True
            )

            board.undo_move(row, col)

            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move

            beta = min(beta, eval_score)

            if beta <= alpha:
                break

        return min_eval, best_move