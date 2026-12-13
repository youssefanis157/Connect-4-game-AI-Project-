"""Section 4: Game Playing using depth-limited Minimax and Alpha-Beta."""

from __future__ import annotations

from dataclasses import dataclass

from game.board import Board, copy_board, get_valid_moves, make_move
from game.rules import get_game_result, other_player
from .common import center_first_moves, evaluate_board


WIN_SCORE = 1_000_000


@dataclass
class MinimaxStats:
    nodes_visited: int = 0
    cutoffs: int = 0


def minimax_value(
    board: Board,
    depth: int,
    current_player: int,
    root_player: int,
    alpha: float,
    beta: float,
    use_alpha_beta: bool,
    stats: MinimaxStats,
) -> int:
    """Return the depth-limited Minimax value of a state."""
    stats.nodes_visited += 1
    result = get_game_result(board)
    if result == root_player:
        return WIN_SCORE + depth
    if result == other_player(root_player):
        return -WIN_SCORE - depth
    if result is not None:  # Draw.
        return 0
    if depth == 0:
        return evaluate_board(board, root_player)

    moves = center_first_moves(board)
    if current_player == root_player:
        value = float("-inf")
        for column in moves:
            child = copy_board(board)
            make_move(child, column, current_player)
            value = max(
                value,
                minimax_value(
                    child, depth - 1, other_player(current_player), root_player,
                    alpha, beta, use_alpha_beta, stats
                ),
            )
            if use_alpha_beta:
                alpha = max(alpha, value)
                if alpha >= beta:
                    stats.cutoffs += 1
                    break
        return int(value)

    value = float("inf")
    for column in moves:
        child = copy_board(board)
        make_move(child, column, current_player)
        value = min(
            value,
            minimax_value(
                child, depth - 1, other_player(current_player), root_player,
                alpha, beta, use_alpha_beta, stats
            ),
        )
        if use_alpha_beta:
            beta = min(beta, value)
            if alpha >= beta:
                stats.cutoffs += 1
                break
    return int(value)


class DepthLimitedMinimaxAgent:
    """Minimax agent without pruning; depth controls how far it looks ahead."""

    name = "Depth-Limited Minimax"

    def __init__(self, depth: int = 4):
        self.depth = max(1, depth)
        self.stats = MinimaxStats()

    def choose_move(self, board: Board, player: int) -> int | None:
        self.stats = MinimaxStats()
        moves = center_first_moves(board)
        if not moves:
            return None

        best_move = moves[0]
        best_value = float("-inf")
        for column in moves:
            child = copy_board(board)
            make_move(child, column, player)
            value = minimax_value(
                child,
                self.depth - 1,
                other_player(player),
                player,
                float("-inf"),
                float("inf"),
                False,
                self.stats,
            )
            if value > best_value:
                best_value = value
                best_move = column
        return best_move


class AlphaBetaAgent(DepthLimitedMinimaxAgent):
    """Depth-limited Minimax enhanced with Alpha-Beta pruning."""

    name = "Minimax + Alpha-Beta"

    def choose_move(self, board: Board, player: int) -> int | None:
        self.stats = MinimaxStats()
        moves = center_first_moves(board)
        if not moves:
            return None

        best_move = moves[0]
        best_value = float("-inf")
        alpha = float("-inf")
        beta = float("inf")

        for column in moves:
            child = copy_board(board)
            make_move(child, column, player)
            value = minimax_value(
                child,
                self.depth - 1,
                other_player(player),
                player,
                alpha,
                beta,
                True,
                self.stats,
            )
            if value > best_value:
                best_value = value
                best_move = column
            alpha = max(alpha, best_value)

        return best_move
