"""Board representation and legal move operations for Connect 4.

The board is stored top row first. A move falls to the lowest empty cell
in the selected column, matching the physical game rules.
"""

from __future__ import annotations

ROWS = 6
COLS = 7
EMPTY = 0
PLAYER_ONE = 1
PLAYER_TWO = 2
DRAW = 3
VALID_PLAYERS = (PLAYER_ONE, PLAYER_TWO)

Board = list[list[int]]


def create_board() -> Board:
    """Return a new empty 6 x 7 board."""
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def is_valid_column(board: Board, column: int) -> bool:
    """Return True when column is in range and its top cell is empty."""
    return (
        isinstance(column, int)
        and 0 <= column < COLS
        and board[0][column] == EMPTY
    )


def get_open_row(board: Board, column: int) -> int | None:
    """Return the lowest empty row in a column, or None if it is full/invalid."""
    if not isinstance(column, int) or not 0 <= column < COLS:
        return None

    for row in range(ROWS - 1, -1, -1):
        if board[row][column] == EMPTY:
            return row
    return None


def get_valid_moves(board: Board) -> list[int]:
    """Return all non-full columns in left-to-right order."""
    return [column for column in range(COLS) if is_valid_column(board, column)]


def make_move(board: Board, column: int, player: int) -> int | None:
    """Drop a player's piece into a column.

    Returns the row where the piece lands. Returns None without changing
    the board when the player or column is invalid, or the column is full.
    """
    if player not in VALID_PLAYERS:
        return None

    row = get_open_row(board, column)
    if row is None:
        return None

    board[row][column] = player
    return row


def copy_board(board: Board) -> Board:
    """Return an independent copy of the board."""
    return [row[:] for row in board]


def print_board(board: Board) -> None:
    """Print the board in a readable console format."""
    symbols = {EMPTY: ".", PLAYER_ONE: "X", PLAYER_TWO: "O"}
    print("  " + "   ".join(str(column + 1) for column in range(COLS)))
    for row in board:
        print("| " + " | ".join(symbols[cell] for cell in row) + " |")
    print("+---" * COLS + "+")
