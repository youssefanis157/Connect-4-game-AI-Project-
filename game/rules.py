"""Win, draw, and turn rules for Connect 4."""

from __future__ import annotations

from .board import (
    Board,
    COLS,
    DRAW,
    EMPTY,
    PLAYER_ONE,
    PLAYER_TWO,
    ROWS,
    VALID_PLAYERS,
    get_valid_moves,
)

# Directions: horizontal, vertical, diagonal down-right, diagonal down-left.
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def other_player(player: int) -> int:
    """Return the opponent of player 1 or player 2."""
    if player == PLAYER_ONE:
        return PLAYER_TWO
    if player == PLAYER_TWO:
        return PLAYER_ONE
    raise ValueError("player must be PLAYER_ONE (1) or PLAYER_TWO (2)")


def winning_line(board: Board, player: int) -> list[tuple[int, int]]:
    """Return the coordinates of four connected pieces, or an empty list."""
    if player not in VALID_PLAYERS:
        return []

    for row in range(ROWS):
        for column in range(COLS):
            if board[row][column] != player:
                continue

            for delta_row, delta_column in DIRECTIONS:
                end_row = row + 3 * delta_row
                end_column = column + 3 * delta_column

                if not (0 <= end_row < ROWS and 0 <= end_column < COLS):
                    continue

                cells = [
                    (row + step * delta_row, column + step * delta_column)
                    for step in range(4)
                ]
                if all(board[r][c] == player for r, c in cells):
                    return cells

    return []


def check_win(board: Board, player: int) -> bool:
    """Return True if player has four connected pieces."""
    return bool(winning_line(board, player))


def is_draw(board: Board) -> bool:
    """Return True when the board is full and neither player has won."""
    if get_valid_moves(board):
        return False
    return not check_win(board, PLAYER_ONE) and not check_win(board, PLAYER_TWO)


def get_game_result(board: Board) -> int | None:
    """Return PLAYER_ONE, PLAYER_TWO, DRAW, or None while game is ongoing."""
    if check_win(board, PLAYER_ONE):
        return PLAYER_ONE
    if check_win(board, PLAYER_TWO):
        return PLAYER_TWO
    if not get_valid_moves(board):
        return DRAW
    return None


def is_terminal(board: Board) -> bool:
    """Return True when the game has a winner or ends in a draw."""
    return get_game_result(board) is not None
