"""Sections 5-6: Knowledge-Based Agent and Logical Inference.

This adapts the logical-agent pattern from Wumpus World to Connect 4:
board observations become facts, inference rules derive conclusions, and the
agent selects an action. Connect 4 is fully observable, so there are no hidden
pits or Wumpus hazards; the transferable idea is percept -> knowledge base ->
inference -> action.
"""

from __future__ import annotations

from game.board import Board, get_valid_moves
from game.rules import check_win, other_player
from .common import best_heuristic_move, immediate_winning_moves, simulate_move
from logic.inference import Rule, backward_chain, forward_chain


CONNECT4_RULES = [
    Rule("R1 - Immediate win", ("winning_move_exists",), "can_win_now"),
    Rule("R2 - Opponent threat", ("opponent_threat_exists",), "must_block_now"),
    Rule("R3 - Safe action", ("safe_move_exists",), "has_safe_move"),
    Rule("R4 - Center preference", ("center_is_safe",), "prefer_center"),
]


def collect_board_facts(board: Board, player: int) -> tuple[set[str], dict[str, list[int]]]:
    """Translate current board percepts into symbolic facts."""
    opponent = other_player(player)
    moves = get_valid_moves(board)
    winning_columns: list[int] = []
    opponent_threat_columns: list[int] = []
    safe_columns: list[int] = []

    for column in moves:
        own_result = simulate_move(board, column, player)
        if own_result is not None and check_win(own_result, player):
            winning_columns.append(column)
            continue

        opponent_result = simulate_move(board, column, opponent)
        if opponent_result is not None and check_win(opponent_result, opponent):
            opponent_threat_columns.append(column)

        # A move is considered safe if it does not give the opponent an
        # immediate winning reply on the next turn.
        if own_result is not None and not immediate_winning_moves(own_result, opponent):
            safe_columns.append(column)

    facts: set[str] = set()
    if winning_columns:
        facts.add("winning_move_exists")
    if opponent_threat_columns:
        facts.add("opponent_threat_exists")
    if safe_columns:
        facts.add("safe_move_exists")
    if 3 in safe_columns:
        facts.add("center_is_safe")

    # Additional percept facts make the knowledge base easier to explain.
    if len(moves) == 0:
        facts.add("board_is_full")
    if winning_columns:
        facts.update(f"winning_move:{col}" for col in winning_columns)
    if opponent_threat_columns:
        facts.update(f"opponent_winning_move:{col}" for col in opponent_threat_columns)
    if safe_columns:
        facts.update(f"safe_move:{col}" for col in safe_columns)

    columns = {
        "winning": winning_columns,
        "opponent_threats": opponent_threat_columns,
        "safe": safe_columns,
    }
    return facts, columns


class ForwardChainingAgent:
    """Use forward chaining to derive action priorities from board facts."""

    name = "Forward Chaining Agent"

    def __init__(self):
        self.last_facts: set[str] = set()
        self.last_trace: list[str] = []

    def choose_move(self, board: Board, player: int) -> int | None:
        facts, columns = collect_board_facts(board, player)
        result = forward_chain(facts, CONNECT4_RULES)
        self.last_facts = result.facts
        self.last_trace = result.trace

        if "can_win_now" in result.facts:
            return best_heuristic_move(board, player, columns["winning"])
        if "must_block_now" in result.facts and columns["opponent_threats"]:
            return best_heuristic_move(board, player, columns["opponent_threats"])
        if "prefer_center" in result.facts:
            return 3
        if "has_safe_move" in result.facts:
            return best_heuristic_move(board, player, columns["safe"])
        return best_heuristic_move(board, player)


class BackwardChainingAgent:
    """Use backward chaining to prove tactical goals before selecting a move."""

    name = "Backward Chaining Agent"

    def __init__(self):
        self.last_facts: set[str] = set()
        self.last_proofs: dict[str, list[str]] = {}

    def choose_move(self, board: Board, player: int) -> int | None:
        facts, columns = collect_board_facts(board, player)
        self.last_facts = facts
        goals = ("can_win_now", "must_block_now", "prefer_center", "has_safe_move")
        proofs = {goal: backward_chain(goal, facts, CONNECT4_RULES) for goal in goals}
        self.last_proofs = {
            goal: proof.trace for goal, proof in proofs.items() if proof.proved
        }

        if proofs["can_win_now"].proved:
            return best_heuristic_move(board, player, columns["winning"])
        if proofs["must_block_now"].proved and columns["opponent_threats"]:
            return best_heuristic_move(board, player, columns["opponent_threats"])
        if proofs["prefer_center"].proved:
            return 3
        if proofs["has_safe_move"].proved:
            return best_heuristic_move(board, player, columns["safe"])
        return best_heuristic_move(board, player)
