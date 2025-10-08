# logic/bot_logic.py
import random
from typing import Tuple, List

class BotPlayer:
    def __init__(self, symbol: str, difficulty: str = "Easy"):
        self.symbol = symbol
        self.difficulty = difficulty  # "Easy", "Medium", "Hard"

    def get_move(self, board: List[List[str]], player_symbol: str = None, opponent_symbol: str = None) -> Tuple[int, int]:
        """Return (row, col) for bot's next move based on difficulty."""
        empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == '']

        if not empty_cells:
            return None

        if self.difficulty == "Easy":
            # Random move
            return random.choice(empty_cells)

        elif self.difficulty == "Medium":
            # Try to win in one move or block opponent
            for r, c in empty_cells:
                # Check winning move
                board[r][c] = self.symbol
                if self._check_winner(board) == self.symbol:
                    board[r][c] = ''
                    return (r, c)
                board[r][c] = ''

            # Block opponent
            if opponent_symbol:
                for r, c in empty_cells:
                    board[r][c] = opponent_symbol
                    if self._check_winner(board) == opponent_symbol:
                        board[r][c] = ''
                        return (r, c)
                    board[r][c] = ''

            return random.choice(empty_cells)

        else:  # Hard
            # Use Minimax for perfect play
            return self._minimax_move(board, self.symbol, opponent_symbol)

    def _check_winner(self, b):
        lines = []
        for i in range(3):
            lines.append([b[i][0], b[i][1], b[i][2]])
            lines.append([b[0][i], b[1][i], b[2][i]])
        lines.append([b[0][0], b[1][1], b[2][2]])
        lines.append([b[0][2], b[1][1], b[2][0]])

        for line in lines:
            if line[0] != '' and line[0] == line[1] == line[2]:
                return line[0]

        if all(cell != '' for row in b for cell in row):
            return "DRAW"

        return None

    def _minimax_move(self, board, symbol, opponent_symbol):
        # Very simple minimax for demonstration
        best_score = -float('inf')
        best_move = None
        for r in range(3):
            for c in range(3):
                if board[r][c] == '':
                    board[r][c] = symbol
                    score = self._minimax(board, False, symbol, opponent_symbol)
                    board[r][c] = ''
                    if score > best_score:
                        best_score = score
                        best_move = (r, c)
        return best_move

    def _minimax(self, board, is_maximizing, symbol, opponent_symbol):
        winner = self._check_winner(board)
        if winner == symbol:
            return 1
        elif winner == opponent_symbol:
            return -1
        elif winner == "DRAW":
            return 0

        empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == '']

        if is_maximizing:
            best_score = -float('inf')
            for r, c in empty_cells:
                board[r][c] = symbol
                score = self._minimax(board, False, symbol, opponent_symbol)
                board[r][c] = ''
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = float('inf')
            for r, c in empty_cells:
                board[r][c] = opponent_symbol
                score = self._minimax(board, True, symbol, opponent_symbol)
                board[r][c] = ''
                best_score = min(best_score, score)
            return best_score
