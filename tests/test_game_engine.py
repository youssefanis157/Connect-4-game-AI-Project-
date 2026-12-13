import unittest

from game.board import (
    COLS,
    DRAW,
    EMPTY,
    PLAYER_ONE,
    PLAYER_TWO,
    ROWS,
    copy_board,
    create_board,
    get_open_row,
    get_valid_moves,
    is_valid_column,
    make_move,
)
from game.rules import (
    check_win,
    get_game_result,
    is_draw,
    is_terminal,
    other_player,
    winning_line,
)


class BoardTests(unittest.TestCase):
    def test_new_board_dimensions_and_contents(self):
        board = create_board()
        self.assertEqual(len(board), ROWS)
        self.assertTrue(all(len(row) == COLS for row in board))
        self.assertTrue(all(cell == EMPTY for row in board for cell in row))

    def test_all_columns_are_initially_valid(self):
        board = create_board()
        self.assertEqual(get_valid_moves(board), list(range(COLS)))

    def test_piece_falls_to_bottom(self):
        board = create_board()
        landed_row = make_move(board, 3, PLAYER_ONE)
        self.assertEqual(landed_row, ROWS - 1)
        self.assertEqual(board[ROWS - 1][3], PLAYER_ONE)

    def test_pieces_stack_from_bottom_up(self):
        board = create_board()
        self.assertEqual(make_move(board, 2, PLAYER_ONE), 5)
        self.assertEqual(make_move(board, 2, PLAYER_TWO), 4)
        self.assertEqual(make_move(board, 2, PLAYER_ONE), 3)
        self.assertEqual(get_open_row(board, 2), 2)

    def test_full_column_is_not_a_valid_move(self):
        board = create_board()
        for move_number in range(ROWS):
            self.assertIsNotNone(make_move(
                board, 0, PLAYER_ONE if move_number % 2 == 0 else PLAYER_TWO
            ))
        before = copy_board(board)
        self.assertFalse(is_valid_column(board, 0))
        self.assertIsNone(make_move(board, 0, PLAYER_ONE))
        self.assertEqual(board, before)
        self.assertNotIn(0, get_valid_moves(board))

    def test_invalid_columns_do_not_change_board(self):
        board = create_board()
        before = copy_board(board)
        for column in (-1, COLS, 1.5, "2"):
            self.assertIsNone(make_move(board, column, PLAYER_ONE))
        self.assertEqual(board, before)

    def test_invalid_player_does_not_change_board(self):
        board = create_board()
        before = copy_board(board)
        self.assertIsNone(make_move(board, 0, EMPTY))
        self.assertIsNone(make_move(board, 0, DRAW))
        self.assertEqual(board, before)

    def test_copy_board_is_independent(self):
        board = create_board()
        copied = copy_board(board)
        make_move(copied, 0, PLAYER_ONE)
        self.assertNotEqual(board, copied)
        self.assertEqual(board[ROWS - 1][0], EMPTY)


class RuleTests(unittest.TestCase):
    def test_horizontal_win(self):
        board = create_board()
        for column in range(4):
            make_move(board, column, PLAYER_ONE)
        self.assertTrue(check_win(board, PLAYER_ONE))
        self.assertEqual(len(winning_line(board, PLAYER_ONE)), 4)

    def test_vertical_win(self):
        board = create_board()
        for _ in range(4):
            make_move(board, 0, PLAYER_TWO)
        self.assertTrue(check_win(board, PLAYER_TWO))

    def test_diagonal_down_right_win(self):
        board = create_board()
        for index in range(4):
            board[2 + index][index] = PLAYER_ONE
        self.assertTrue(check_win(board, PLAYER_ONE))

    def test_diagonal_down_left_win(self):
        board = create_board()
        for index in range(4):
            board[2 + index][6 - index] = PLAYER_TWO
        self.assertTrue(check_win(board, PLAYER_TWO))

    def test_three_connected_pieces_are_not_a_win(self):
        board = create_board()
        for column in range(3):
            make_move(board, column, PLAYER_ONE)
        self.assertFalse(check_win(board, PLAYER_ONE))

    def test_winning_line_returns_four_coordinates(self):
        board = create_board()
        for column in range(4):
            make_move(board, column, PLAYER_ONE)
        line = winning_line(board, PLAYER_ONE)
        self.assertEqual(len(line), 4)
        self.assertTrue(all(board[row][column] == PLAYER_ONE for row, column in line))

    def test_ongoing_game_result_is_none(self):
        board = create_board()
        make_move(board, 3, PLAYER_ONE)
        self.assertIsNone(get_game_result(board))
        self.assertFalse(is_terminal(board))
        self.assertFalse(is_draw(board))

    def test_draw_detection(self):
        board = [
            [PLAYER_ONE if (column // 2 + row) % 2 == 0 else PLAYER_TWO
             for column in range(COLS)]
            for row in range(ROWS)
        ]
        self.assertFalse(check_win(board, PLAYER_ONE))
        self.assertFalse(check_win(board, PLAYER_TWO))
        self.assertTrue(is_draw(board))
        self.assertEqual(get_game_result(board), DRAW)
        self.assertTrue(is_terminal(board))

    def test_other_player(self):
        self.assertEqual(other_player(PLAYER_ONE), PLAYER_TWO)
        self.assertEqual(other_player(PLAYER_TWO), PLAYER_ONE)
        with self.assertRaises(ValueError):
            other_player(EMPTY)


if __name__ == "__main__":
    unittest.main()
