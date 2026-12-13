"""Shared helpers and heuristic evaluation for Connect 4 agents."""

from __future__ import annotations

from game.board import (
    Board,
    COLS,
    EMPTY,
    PLAYER_ONE,
    PLAYER_TWO,
    copy_board,
    get_valid_moves,
    make_move,
)
from game.rules import check_win, other_player


def board_key(board: Board) -> tuple[tuple[int, ...], ...]:
    """Convert a mutable board into a hashable state key."""
    return tuple(tuple(row) for row in board)


def simulate_move(board: Board, column: int, player: int) -> Board | None:
    """Return a new board after a move, or None if the move is illegal."""
    next_board = copy_board(board)
    if make_move(next_board, column, player) is None:
        return None
    return next_board


def immediate_winning_moves(board: Board, player: int) -> list[int]:
    """Return columns in which player can win immediately."""
    winning_moves: list[int] = []
    for column in get_valid_moves(board):
        next_board = simulate_move(board, column, player)
        if next_board is not None and check_win(next_board, player):
            winning_moves.append(column)
    return winning_moves


def center_first_moves(board: Board) -> list[int]:
    """Return legal moves ordered from the center toward the edges."""
    center = COLS // 2
    return sorted(get_valid_moves(board), key=lambda col: (abs(col - center), col))


def all_windows(board: Board):
    """Yield every horizontal, vertical and diagonal group of four cells."""
    rows = len(board)
    cols = len(board[0]) if rows else 0

    # Horizontal windows.
    for row in range(rows):
        for col in range(cols - 3):
            yield [board[row][col + offset] for offset in range(4)]

    # Vertical windows.
    for row in range(rows - 3):
        for col in range(cols):
            yield [board[row + offset][col] for offset in range(4)]

    # Diagonal down-right windows.
    for row in range(rows - 3):
        for col in range(cols - 3):
            yield [board[row + offset][col + offset] for offset in range(4)]

    # Diagonal up-right windows.
    for row in range(3, rows):
        for col in range(cols - 3):
            yield [board[row - offset][col + offset] for offset in range(4)]


def evaluate_window(window: list[int], player: int) -> int:
    """Score one group of four cells from the given player's perspective."""
    opponent = other_player(player)
    own_count = window.count(player)
    opponent_count = window.count(opponent)
    empty_count = window.count(EMPTY)

    if own_count == 4:
        return 100_000
    if opponent_count == 4:
        return -100_000

    score = 0
    if own_count == 3 and empty_count == 1:
        score += 120
    elif own_count == 2 and empty_count == 2:
        score += 12
    elif own_count == 1 and empty_count == 3:
        score += 1

    if opponent_count == 3 and empty_count == 1:
        score -= 140
    elif opponent_count == 2 and empty_count == 2:
        score -= 14

    return score


def evaluate_board(board: Board, player: int) -> int:
    """Evaluate a board from player's perspective using open four-cell windows."""
    score = 0
    center_col = COLS // 2
    center_count = sum(row[center_col] == player for row in board)
    opponent = other_player(player)
    opponent_center_count = sum(row[center_col] == opponent for row in board)
    score += 8 * center_count
    score -= 8 * opponent_center_count

    for window in all_windows(board):
        score += evaluate_window(window, player)

    return score


def best_heuristic_move(board: Board, player: int, allowed_moves: list[int] | None = None) -> int | None:
    """Choose the legal move with the highest one-ply heuristic score."""
    moves = allowed_moves if allowed_moves is not None else center_first_moves(board)
    if not moves:
        return None

    opponent = other_player(player)
    best_move: int | None = None
    best_score = float("-inf")

    for column in moves:
        next_board = simulate_move(board, column, player)
        if next_board is None:
            continue

        if check_win(next_board, player):
            return column

        score = evaluate_board(next_board, player)
        # A one-ply agent should avoid moves that allow an immediate reply win.
        opponent_wins = immediate_winning_moves(next_board, opponent)
        score -= 50_000 * len(opponent_wins)

        if score > best_score:
            best_score = score
            best_move = column

    return best_move
