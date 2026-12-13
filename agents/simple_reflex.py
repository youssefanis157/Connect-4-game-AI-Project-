"""Section 1: Rule-Based AI / Simple Reflex Agent."""

from __future__ import annotations

from game.board import Board, get_valid_moves
from game.rules import other_player
from .common import best_heuristic_move, immediate_winning_moves


class SimpleReflexAgent:
    """Choose actions using condition-action rules based on the current board."""

    name = "Simple Reflex"

    def choose_move(self, board: Board, player: int) -> int | None:
        moves = get_valid_moves(board)
        if not moves:
            return None

        # Rule 1: If I can win now, take the winning move.
        my_wins = immediate_winning_moves(board, player)
        if my_wins:
            return my_wins[0]

        # Rule 2: If the opponent can win next turn, block that column.
        opponent = other_player(player)
        opponent_wins = immediate_winning_moves(board, opponent)
        if opponent_wins:
            blocking_moves = [col for col in opponent_wins if col in moves]
            if blocking_moves:
                return best_heuristic_move(board, player, blocking_moves)

        # Rule 3: Otherwise choose the best immediate safe-looking move.
        return best_heuristic_move(board, player, moves)
