"""Temporary console demo for testing Phase 1 before the Pygame interface."""

from game.board import PLAYER_ONE, PLAYER_TWO, create_board, make_move, print_board
from game.rules import get_game_result, other_player


def main() -> None:
    board = create_board()
    current_player = PLAYER_ONE

    print("\nCONNECT 4 - PHASE 1 ENGINE DEMO")
    print("Player 1 = X | Player 2 = O")
    print("Choose a column from 1 to 7. Enter q to quit.\n")

    while True:
        print_board(board)
        raw_column = input(f"Player {current_player} - choose a column: ").strip().lower()

        if raw_column == "q":
            print("Game closed.")
            break

        try:
            column = int(raw_column) - 1
        except ValueError:
            print("Please enter a number from 1 to 7.\n")
            continue

        landed_row = make_move(board, column, current_player)
        if landed_row is None:
            print("Invalid move: choose a non-full column from 1 to 7.\n")
            continue

        result = get_game_result(board)
        if result == PLAYER_ONE:
            print_board(board)
            print("Player 1 (X) wins!")
            break
        if result == PLAYER_TWO:
            print_board(board)
            print("Player 2 (O) wins!")
            break
        if result is not None:
            print_board(board)
            print("The game is a draw!")
            break

        current_player = other_player(current_player)


if __name__ == "__main__":
    main()
