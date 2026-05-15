import time
import random
from core.board import Board
from core.constants import *

from ai.minimax import minimax
from ai.alphabeta import alpha_beta

class Game:

    def __init__(self):
        self.board = Board()

    def human_turn(self):

        while True:

            row = int(input("Row: "))
            col = int(input("Col: "))

            if self.board.is_valid_move(row, col):
                self.board.make_move(row, col, HUMAN)
                break

            print("Invalid move!")

    def ai_turn_minimax(self):

        print("AI thinking...")

        start = time.time()

        score, move = minimax(
            self.board,
            depth=2,
            maximizing_player=True
        )

        end = time.time()

        if move:
            row, col = move
            self.board.make_move(row, col, AI)

        print(f"AI move: {move}")
        print(f"Score: {score}")
        print(f"Time: {end-start:.4f}s")

    def ai_turn_alphabeta(self):

        print("AI thinking...")

        start = time.time()

        score, move = alpha_beta(
            self.board,
            depth=3,
            alpha=MIN_SCORE,
            beta=MAX_SCORE,
            maximizing_player=True
        )

        end = time.time()

        if move:
            row, col = move
            self.board.make_move(row, col, AI)

        print(f"AI move: {move}")
        print(f"Score: {score}")
        print(f"Time: {end-start:.4f}s")

    def run(self):

        current_player = random.choice([HUMAN, AI])

        print(f"{current_player} goes first!")

        while True:

            self.board.display()

            if current_player == HUMAN:
                self.human_turn()

            else:
                self.ai_turn_alphabeta()

            if self.board.check_winner(current_player):

                self.board.display()

                print(f"{current_player} wins!")

                break

            if self.board.is_full():

                self.board.display()

                print("Draw!")

                break

            if current_player == HUMAN:
                current_player = AI
            else:
                current_player = HUMAN