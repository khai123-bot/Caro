import time

from ai.minimax import minimax
from ai.alphabeta import alpha_beta

from core.constants import *

def benchmark(board):

    print("===== MINIMAX =====")

    start = time.time()

    score, move = minimax(
        board,
        depth=3,
        maximizing_player=True
    )

    end = time.time()

    print(f"Move: {move}")
    print(f"Score: {score}")
    print(f"Time: {end-start:.4f}s")

    print()

    print("===== ALPHA-BETA =====")

    start = time.time()

    score, move = alpha_beta(
        board,
        depth=3,
        alpha=MIN_SCORE,
        beta=MAX_SCORE,
        maximizing_player=True
    )

    end = time.time()

    print(f"Move: {move}")
    print(f"Score: {score}")
    print(f"Time: {end-start:.4f}s")