from core.constants import *

class Board:
    def __init__(self):
        self.size = BOARD_SIZE
        self.grid = [
            [EMPTY for _ in range(self.size)]
            for _ in range(self.size)
        ]

    def display(self):
        print()

        print("  ", end="")
        for c in range(self.size):
            print(c, end=" ")
        print()

        for r in range(self.size):
            print(r, end=" ")
            for c in range(self.size):
                print(self.grid[r][c], end=" ")
            print()

        print()

    def is_valid_move(self, row, col):
        return (
            0 <= row < self.size and
            0 <= col < self.size and
            self.grid[row][col] == EMPTY
        )

    def make_move(self, row, col, player):
        self.grid[row][col] = player

    def undo_move(self, row, col):
        self.grid[row][col] = EMPTY

    def get_valid_moves(self):
        moves = []

        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == EMPTY:
                    moves.append((r, c))

        return moves

    def is_full(self):
        return len(self.get_valid_moves()) == 0

    def check_winner(self, player):
        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (1, -1)
        ]

        for r in range(self.size):
            for c in range(self.size):

                if self.grid[r][c] != player:
                    continue

                for dr, dc in directions:
                    count = 0

                    for k in range(WIN_LENGTH):
                        nr = r + dr * k
                        nc = c + dc * k

                        if (
                            0 <= nr < self.size and
                            0 <= nc < self.size and
                            self.grid[nr][nc] == player
                        ):
                            count += 1
                        else:
                            break

                    if count == WIN_LENGTH:
                        return True

        return False