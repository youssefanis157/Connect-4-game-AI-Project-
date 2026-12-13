"""Play Connect 4 against one of the AI agents from the course labs."""

from __future__ import annotations

import time

from agents.registry import AGENT_NAMES, create_agent
from game.board import PLAYER_ONE, PLAYER_TWO, create_board, make_move, print_board
from game.rules import get_game_result, other_player


def choose_agent():
    print("\nCONNECT 4 - AI LAB ARENA")
    print("Choose an AI agent:")
    for key, name in AGENT_NAMES.items():
        print(f"  {key}. {name}")

    while True:
        choice = input("Your choice (1-9): ").strip()
        if choice in AGENT_NAMES:
            return create_agent(choice)
        print("Please enter a number from 1 to 9.")


def show_agent_stats(agent, elapsed: float) -> None:
    print(f"AI thinking time: {elapsed:.4f} seconds")
    if hasattr(agent, "stats"):
        print(f"Nodes visited: {agent.stats.nodes_visited}")
        print(f"Alpha-Beta cutoffs: {agent.stats.cutoffs}")
    elif hasattr(agent, "nodes_expanded"):
        print(f"Nodes evaluated: {agent.nodes_expanded}")
    elif hasattr(agent, "last_result"):
        print(f"Search nodes expanded: {agent.last_result.expanded_nodes}")
        print(f"Winning path found: {agent.last_result.found}")
    elif hasattr(agent, "last_trace"):
        print("Forward-chaining inference trace:")
        for step in agent.last_trace or ["No new rule was triggered."]:
            print(f"  - {step}")
    elif hasattr(agent, "last_proofs"):
        print("Backward-chaining proofs:")
        for goal, proof_steps in agent.last_proofs.items():
            print(f"  - {goal}: {' -> '.join(proof_steps)}")


def main() -> None:
    agent = choose_agent()
    board = create_board()
    current_player = PLAYER_ONE

    print(f"\nYou are X (Player 1). AI is O (Player 2) using {agent.name}.")
    print("Choose a column from 1 to 7. Enter q to quit.\n")

    while True:
        print_board(board)

        if current_player == PLAYER_ONE:
            raw = input("Your move: ").strip().lower()
            if raw == "q":
                print("Game closed.")
                return
            try:
                column = int(raw) - 1
            except ValueError:
                print("Enter a number from 1 to 7.\n")
                continue
        else:
            start = time.perf_counter()
            column = agent.choose_move(board, PLAYER_TWO)
            elapsed = time.perf_counter() - start
            if column is None:
                print("AI has no legal move.")
                break
            print(f"AI chooses column {column + 1}.")
            show_agent_stats(agent, elapsed)

        landed_row = make_move(board, column, current_player)
        if landed_row is None:
            print("Invalid move. Choose a non-full column from 1 to 7.\n")
            continue

        result = get_game_result(board)
        if result == PLAYER_ONE:
            print_board(board)
            print("You win!")
            break
        if result == PLAYER_TWO:
            print_board(board)
            print("AI wins!")
            break
        if result is not None:
            print_board(board)
            print("Draw!")
            break

        current_player = other_player(current_player)


if __name__ == "__main__":
    main()
