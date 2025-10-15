# Tic Tac Toe Game System Design
## Overview

The Tic Tac Toe game system will be implemented in a single Python module named `tiktaktoe.py`. The module will contain a single class `Tiktaktoe` that encapsulates the game logic.

## Tiktaktoe Class

### Attributes

* `board`: A 3x3 grid representing the current state of the game board.
* `turn`: A string indicating whose turn it is, either 'X' or 'O'.
* `ai_opponent`: A boolean indicating whether the game is against a simple AI opponent.

### Methods

#### Initialization

* `__init__(self, ai_opponent=False)`: Initializes the game board and sets the current turn to 'X'. The `ai_opponent` parameter determines whether the game is against a simple AI opponent.

#### Game Board Management

* `get_board_state(self)`: Returns the current state of the game board as a 3x3 grid.
* `reset_game(self)`: Resets the game board and sets the current turn to 'X'.

#### Game Play

* `make_move(self, row, col)`: Places a mark on the game board at the specified row and column. If the cell is already occupied, raises a `ValueError`.
* `ai_make_move(self)`: If the game is against a simple AI opponent, automatically selects a valid empty cell for its move.

#### Game State Checking

* `check_win(self)`: Checks if there is a winner and returns the winner's mark ('X' or 'O') if there is one, otherwise returns `None`.
* `check_draw(self)`: Checks if the game is a draw (no empty cells and no winner) and returns `True` if it is, otherwise returns `False`.

#### Turn Management

* `switch_turn(self)`: Switches the current turn to the other player.

## Method Signatures

```python
class Tiktaktoe:
    def __init__(self, ai_opponent: bool = False) -> None:
        pass

    def get_board_state(self) -> list[list[str]]:
        pass

    def reset_game(self) -> None:
        pass

    def make_move(self, row: int, col: int) -> None:
        pass

    def ai_make_move(self) -> None:
        pass

    def check_win(self) -> str | None:
        pass

    def check_draw(self) -> bool:
        pass

    def switch_turn(self) -> None:
        pass
```

## Example Usage

```python
game = Tiktaktoe(ai_opponent=True)
print(game.get_board_state())
game.make_move(0, 0)
print(game.get_board_state())
game.ai_make_move()
print(game.get_board_state())
print(game.check_win())
print(game.check_draw())
game.reset_game()
print(game.get_board_state())
```

This design provides a clear and concise implementation of the Tic Tac Toe game system, meeting all the requirements specified. The `Tiktaktoe` class encapsulates the game logic, and its methods provide a simple and intuitive interface for interacting with the game.