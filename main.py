#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

requirements = """
A simple Tic Tac Toe game system.
The system should allow two players to play Tic Tac Toe on a 3x3 grid.
The players should take turns placing their mark (X or O) on an empty cell.
The system should prevent players from placing a mark on an already occupied cell.
The system should detect and announce when a player wins the game (three in a row horizontally, vertically, or diagonally).
The system should detect and announce when the game ends in a draw (no empty cells and no winner).
The system should allow the game to be reset and started again.
The system should maintain the current state of the board and whose turn it is.
The system should allow a human player to play against another human or against a simple AI opponent.
The simple AI should automatically select a valid empty cell for its move.
The system should provide a method to get the current board state at any time.
The module should be self-contained and ready to be tested or used with a simple Gradio UI.
"""


module_name = "tiktaktoe.py"
class_name = "tiktaktoe"

def run():
    """
    Run the crew.
    """
    inputs = {
        'requirements' : requirements,
        'module_name' : module_name,
        'class_name' : class_name
    }
    
    try:
        EngineeringTeam().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
