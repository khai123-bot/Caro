from core.board import Board
from core.constants import *

def create_test_state_1():

    board = Board()

    board.make_move(4, 4, HUMAN)
    board.make_move(4, 5, AI)

    return board

def create_test_state_2():

    board = Board()

    board.make_move(2, 2, HUMAN)
    board.make_move(2, 3, HUMAN)
    board.make_move(5, 5, AI)

    return board