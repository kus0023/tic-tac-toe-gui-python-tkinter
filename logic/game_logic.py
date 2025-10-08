# logic/game_logic.py
from typing import Optional, List, Tuple

class TicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        # board is 3x3 list of strings: '' when empty, else symbol
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.moves = []  # list of (row, col, symbol) for recording

    def make_move(self, row: int, col: int, symbol: str) -> bool:
        if self.board[row][col] != '':
            return False
        self.board[row][col] = symbol
        self.moves.append((row, col, symbol))
        return True

    def check_winner(self) -> Optional[str]:
        # returns symbol of winner, or 'DRAW' string if draw, or None if game ongoing
        b = self.board
        lines = []

        # rows and columns
        for i in range(3):
            lines.append([b[i][0], b[i][1], b[i][2]])
            lines.append([b[0][i], b[1][i], b[2][i]])
        # diagonals
        lines.append([b[0][0], b[1][1], b[2][2]])
        lines.append([b[0][2], b[1][1], b[2][0]])

        for line in lines:
            if line[0] != '' and line[0] == line[1] == line[2]:
                return line[0]

        # draw check
        if all(cell != '' for row in b for cell in row):
            return "DRAW"

        return None

    def get_moves(self) -> List[Tuple[int, int, str]]:
        return self.moves.copy()
