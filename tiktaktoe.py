import random
from copy import deepcopy
from typing import List, Optional


class Tiktaktoe:
    """
    Simple Tic Tac Toe game engine.

    Attributes
    ----------
    board : List[List[str]]
        3x3 grid holding 'X', 'O', or '' for empty cells.
    turn : str
        Current player turn, either 'X' or 'O'.
    ai_opponent : bool
        If True, the opponent for player 'O' (or 'X' depending on who starts) is a simple AI
        that picks a random empty cell.
    """

    def __init__(self, ai_opponent: bool = False) -> None:
        """
        Initialise a new game.

        Parameters
        ----------
        ai_opponent : bool, optional
            Whether the game includes a simple AI opponent, by default False.
        """
        self.ai_opponent: bool = ai_opponent
        self.reset_game()

    def get_board_state(self) -> List[List[str]]:
        """
        Return a deep copy of the current board state.

        Returns
        -------
        List[List[str]]
            3x3 list representing the board.
        """
        return deepcopy(self.board)

    def reset_game(self) -> None:
        """Reset the board to an empty state and set turn to 'X'."""
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.turn = "X"

    def make_move(self, row: int, col: int) -> None:
        """
        Place the current player's mark at the specified location.

        Parameters
        ----------
        row : int
            Row index (0‑2).
        col : int
            Column index (0‑2).

        Raises
        ------
        ValueError
            If the coordinates are out of range or the cell is already occupied.
        """
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("Row and column must be between 0 and 2 inclusive.")
        if self.board[row][col] != "":
            raise ValueError("Cell is already occupied.")
        self.board[row][col] = self.turn
        # after a successful move, switch turn unless the game has ended
        if not self.check_win() and not self.check_draw():
            self.switch_turn()

    def ai_make_move(self) -> None:
        """
        Let the simple AI make a move by selecting a random empty cell.

        Raises
        ------
        RuntimeError
            If the game was not configured for an AI opponent.
        """
        if not self.ai_opponent:
            raise RuntimeError("AI opponent is not enabled for this game.")
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ""]
        if not empty_cells:
            return  # No move possible
        row, col = random.choice(empty_cells)
        self.board[row][col] = self.turn
        if not self.check_win() and not self.check_draw():
            self.switch_turn()

    def check_win(self) -> Optional[str]:
        """
        Determine if there is a winner.

        Returns
        -------
        str or None
            Returns 'X' or 'O' if a player has three in a row; otherwise None.
        """
        lines = []

        # rows and columns
        for i in range(3):
            lines.append(self.board[i])                     # row i
            lines.append([self.board[0][i], self.board[1][i], self.board[2][i]])  # column i

        # diagonals
        lines.append([self.board[i][i] for i in range(3)])
        lines.append([self.board[i][2 - i] for i in range(3)])

        for line in lines:
            if line[0] != "" and line[0] == line[1] == line[2]:
                return line[0]
        return None

    def check_draw(self) -> bool:
        """
        Check if the game ended in a draw.

        Returns
        -------
        bool
            True if the board is full and there is no winner.
        """
        if any(self.board[r][c] == "" for r in range(3) for c in range(3)):
            return False
        return self.check_win() is None

    def switch_turn(self) -> None:
        """Switch the current player turn."""
        self.turn = "O" if self.turn == "X" else "X"

    # Optional: nice string representation for debugging / UI
    def __str__(self) -> str:
        def cell_repr(val: str) -> str:
            return val if val != "" else " "
        rows = [" | ".join(cell_repr(v) for v in row) for row in self.board]
        return "\n---------\n".join(rows)

    def __repr__(self) -> str:
        return f"Tiktaktoe(board={self.board}, turn='{self.turn}', ai_opponent={self.ai_opponent})"