"""Section 3: Informed Search using Greedy Best-First and A*."""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from itertools import count

from game.board import Board, copy_board, get_valid_moves, make_move
from game.rules import get_game_result, other_player
from .common import board_key, best_heuristic_move


@dataclass
class GreedySearchResult:
    move: int | None
    found: bool
    path: tuple[int, ...]
    expanded_nodes: int


def greedy_best_first_search(
    board: Board,
    player: int,
    max_depth: int = 6,
    max_nodes: int = 4_000,
) -> GreedySearchResult:
    """Search for a winning path, prioritizing the lowest heuristic h(n)."""
    root_key = board_key(board)
    root_h = estimate_moves_to_win(board, player)
    if root_h is None:
        return GreedySearchResult(None, False, tuple(), 0)

    serial = count()
    frontier = [(root_h, 0, next(serial), root_key, player, None, tuple())]
    visited = {(root_key, player)}
    expanded = 0

    while frontier and expanded < max_nodes:
        _, depth, _, state_key, current_player, first_move, path = heapq.heappop(frontier)
        expanded += 1
        current_board = [list(row) for row in state_key]
        current_result = get_game_result(current_board)
        if current_result == player:
            return GreedySearchResult(first_move, True, path, expanded)
        if current_result is not None or depth >= max_depth:
            continue

        for column in sorted(get_valid_moves(current_board), key=lambda col: (abs(col - 3), col)):
            child_board = copy_board(current_board)
            make_move(child_board, column, current_player)
            child_path = path + (column,)
            child_first_move = column if first_move is None else first_move
            result = get_game_result(child_board)

            if result is not None and result != player:
                continue

            heuristic = 0 if result == player else estimate_moves_to_win(child_board, player)
            if heuristic is None:
                continue

            next_turn = other_player(current_player)
            child_key = board_key(child_board)
            state_id = (child_key, next_turn)
            if state_id in visited:
                continue
            visited.add(state_id)
            heapq.heappush(
                frontier,
                (
                    heuristic,
                    depth + 1,
                    next(serial),
                    child_key,
                    next_turn,
                    child_first_move,
                    child_path,
                ),
            )

    return GreedySearchResult(None, False, tuple(), expanded)


class GreedyAgent:
    """Greedy Best-First Search agent; prioritizes nodes with the lowest h(n)."""

    name = "Greedy Best-First"

    def __init__(self, max_depth: int = 6, max_nodes: int = 4_000):
        self.max_depth = max_depth
        self.max_nodes = max_nodes
        self.last_result = GreedySearchResult(None, False, tuple(), 0)

    def choose_move(self, board: Board, player: int) -> int | None:
        self.last_result = greedy_best_first_search(
            board, player, self.max_depth, self.max_nodes
        )
        if self.last_result.found:
            return self.last_result.move
        # Keep the game playable when the bounded search cannot find a path.
        return best_heuristic_move(board, player)


@dataclass
class AStarResult:
    move: int | None
    found: bool
    path: tuple[int, ...]
    expanded_nodes: int


def estimate_moves_to_win(board: Board, player: int) -> int | None:
    """Lower-bound estimate: own pieces still needed in the best unblocked window.

    A window containing an opponent piece can never become this player's winning
    line, because Connect 4 pieces are never removed.
    """
    from .common import all_windows

    opponent = other_player(player)
    best_own_count = -1
    for window in all_windows(board):
        if opponent not in window:
            best_own_count = max(best_own_count, window.count(player))

    if best_own_count < 0:
        return None
    return max(0, 4 - best_own_count)


def astar_search(
    board: Board,
    player: int,
    max_depth: int = 6,
    max_nodes: int = 4_000,
) -> AStarResult:
    """Run A* over alternating legal moves to find a path ending in player's win.

    As with BFS/DFS, the path formulation is a reachability demonstration and
    assumes the opponent may follow a path favorable to the searching player.
    It is not an adversarial strategy. The heuristic is a lower bound on the
    number of additional own pieces needed in an unblocked four-cell window.
    """
    root_key = board_key(board)
    root_h = estimate_moves_to_win(board, player)
    if root_h is None:
        return AStarResult(None, False, tuple(), 0)

    serial = count()
    # heap item: f, g, tie-breaker, board key, turn, first move, path
    frontier = [(root_h, 0, next(serial), root_key, player, None, tuple())]
    best_g = {(root_key, player): 0}
    expanded = 0

    while frontier and expanded < max_nodes:
        _, depth, _, state_key, current_player, first_move, path = heapq.heappop(frontier)
        if depth != best_g.get((state_key, current_player)):
            continue

        expanded += 1
        current_board = [list(row) for row in state_key]
        current_result = get_game_result(current_board)
        if current_result == player:
            return AStarResult(first_move, True, path, expanded)
        if current_result is not None or depth >= max_depth:
            continue

        for column in sorted(get_valid_moves(current_board), key=lambda col: (abs(col - 3), col)):
            child_board = copy_board(current_board)
            make_move(child_board, column, current_player)
            child_path = path + (column,)
            child_first_move = column if first_move is None else first_move
            result = get_game_result(child_board)

            if result is not None and result != player:
                continue

            heuristic = 0 if result == player else estimate_moves_to_win(child_board, player)
            if heuristic is None:
                continue

            next_turn = other_player(current_player)
            child_key = board_key(child_board)
            child_depth = depth + 1
            state_id = (child_key, next_turn)
            if child_depth >= best_g.get(state_id, float("inf")):
                continue

            best_g[state_id] = child_depth
            heapq.heappush(
                frontier,
                (
                    child_depth + heuristic,
                    child_depth,
                    next(serial),
                    child_key,
                    next_turn,
                    child_first_move,
                    child_path,
                ),
            )

    return AStarResult(None, False, tuple(), expanded)


class AStarAgent:
    name = "A* Search"

    def __init__(self, max_depth: int = 6, max_nodes: int = 4_000):
        self.max_depth = max_depth
        self.max_nodes = max_nodes
        self.last_result = AStarResult(None, False, tuple(), 0)

    def choose_move(self, board: Board, player: int) -> int | None:
        self.last_result = astar_search(board, player, self.max_depth, self.max_nodes)
        if self.last_result.found:
            return self.last_result.move
        # A* may not find a winning path within the resource limit; use a
        # one-ply heuristic fallback so the game can continue.
        return best_heuristic_move(board, player)
