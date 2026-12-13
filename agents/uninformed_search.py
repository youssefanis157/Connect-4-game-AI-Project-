"""Section 2: Uninformed Tree Search using BFS and DFS.

These agents search for a reachable winning sequence in the game-state graph.
The search treats the opponent's future choices as part of a path, not as an
adversary trying to stop the player. This is useful for demonstrating BFS/DFS,
but it is not a sound replacement for Minimax in competitive play.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

from game.board import Board, copy_board, get_valid_moves, make_move
from game.rules import get_game_result, other_player
from .common import board_key


@dataclass
class SearchResult:
    move: int | None
    found: bool
    path: tuple[int, ...]
    expanded_nodes: int


def uninformed_search(
    board: Board,
    player: int,
    algorithm: str = "bfs",
    max_depth: int = 5,
    max_nodes: int = 5_000,
) -> SearchResult:
    """Find a path to a win using BFS or DFS, within explicit limits."""
    algorithm = algorithm.lower()
    if algorithm not in {"bfs", "dfs"}:
        raise ValueError("algorithm must be 'bfs' or 'dfs'")

    root_key = board_key(board)
    root = (root_key, player, 0, None, tuple())
    frontier = deque([root]) if algorithm == "bfs" else [root]
    visited = {(root_key, player)}
    expanded = 0

    while frontier and expanded < max_nodes:
        if algorithm == "bfs":
            state_key, current_player, depth, first_move, path = frontier.popleft()
        else:
            state_key, current_player, depth, first_move, path = frontier.pop()

        expanded += 1
        current_board = [list(row) for row in state_key]
        if depth >= max_depth or get_game_result(current_board) is not None:
            continue

        moves = get_valid_moves(current_board)
        # Reverse insertion for DFS so it explores low-numbered columns first.
        if algorithm == "dfs":
            moves = list(reversed(moves))

        for column in moves:
            child_board = copy_board(current_board)
            if make_move(child_board, column, current_player) is None:
                continue

            child_path = path + (column,)
            child_first_move = column if first_move is None else first_move
            result = get_game_result(child_board)

            if result == player:
                return SearchResult(child_first_move, True, child_path, expanded)
            if result is not None:
                continue

            next_player = other_player(current_player)
            child_key = board_key(child_board)
            state_id = (child_key, next_player)
            if state_id in visited:
                continue
            visited.add(state_id)
            node = (child_key, next_player, depth + 1, child_first_move, child_path)

            if algorithm == "bfs":
                frontier.append(node)
            else:
                frontier.append(node)

    return SearchResult(None, False, tuple(), expanded)


class BFSAgent:
    name = "BFS Search"

    def __init__(self, max_depth: int = 5, max_nodes: int = 5_000):
        self.max_depth = max_depth
        self.max_nodes = max_nodes
        self.last_result = SearchResult(None, False, tuple(), 0)

    def choose_move(self, board: Board, player: int) -> int | None:
        self.last_result = uninformed_search(
            board, player, "bfs", self.max_depth, self.max_nodes
        )
        if self.last_result.found:
            return self.last_result.move
        moves = get_valid_moves(board)
        return moves[0] if moves else None


class DFSAgent:
    name = "DFS Search"

    def __init__(self, max_depth: int = 5, max_nodes: int = 5_000):
        self.max_depth = max_depth
        self.max_nodes = max_nodes
        self.last_result = SearchResult(None, False, tuple(), 0)

    def choose_move(self, board: Board, player: int) -> int | None:
        self.last_result = uninformed_search(
            board, player, "dfs", self.max_depth, self.max_nodes
        )
        if self.last_result.found:
            return self.last_result.move
        moves = get_valid_moves(board)
        return moves[0] if moves else None
