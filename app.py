import random
from copy import deepcopy
from typing import List, Optional
import gradio as gr
from functools import partial

# Backend import (assumes tiktaktoe.py is in the same directory)
from tiktaktoe import Tiktaktoe


def render_board_text(game: Tiktaktoe) -> str:
    board = game.get_board_state()
    rows = []
    for r in board:
        rows.append(" | ".join(cell if cell else " " for cell in r))
    return "\n".join(rows)


def start_game(ai: bool):
    """Create a new game instance."""
    game = Tiktaktoe(ai_opponent=ai)
    board_txt = render_board_text(game)
    status = f"Game started. Turn: {game.turn}"
    return game, board_txt, status


def reset_game(game: Tiktaktoe):
    """Reset the current game."""
    game.reset_game()
    board_txt = render_board_text(game)
    status = f"Game reset. Turn: {game.turn}"
    return game, board_txt, status


def player_move(game: Tiktaktoe, row: int, col: int):
    """Handle a human move (and AI move if enabled)."""
    try:
        game.make_move(row, col)
    except ValueError as e:
        board_txt = render_board_text(game)
        return game, board_txt, str(e)

    # If AI is enabled and it's AI's turn (we let AI play as 'O')
    if game.ai_opponent and game.turn == "O":
        game.ai_make_move()

    board_txt = render_board_text(game)
    winner = game.check_win()
    if winner:
        status = f"Player {winner} wins!"
    elif game.check_draw():
        status = "Draw!"
    else:
        status = f"Turn: {game.turn}"
    return game, board_txt, status


# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("# Tic‑Tac‑Toe Demo")

    with gr.Row():
        ai_checkbox = gr.Checkbox(label="Play vs AI (AI is O)", value=False)
        start_btn = gr.Button("Start New Game")
        reset_btn = gr.Button("Reset Game")

    board_output = gr.Textbox(label="Board", lines=5, interactive=False)
    status_output = gr.Textbox(label="Status", lines=1, interactive=False)

    # Holds the Tiktaktoe instance between interactions
    state = gr.State()

    # Start / Reset actions
    start_btn.click(fn=start_game,
                    inputs=ai_checkbox,
                    outputs=[state, board_output, status_output])
    reset_btn.click(fn=reset_game,
                    inputs=state,
                    outputs=[state, board_output, status_output])

    # 3x3 grid of move buttons
    with gr.Column():
        for i in range(3):
            with gr.Row():
                for j in range(3):
                    btn = gr.Button(f"{i},{j}")
                    btn.click(fn=partial(player_move, row=i, col=j),
                              inputs=state,
                              outputs=[state, board_output, status_output])

if __name__ == "__main__":
    demo.launch()