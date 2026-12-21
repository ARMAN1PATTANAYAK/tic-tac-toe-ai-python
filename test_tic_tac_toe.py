"""Unit tests for Tic-Tac-Toe AI."""

import unittest
from unittest import mock

import tic_tac_toe as ttt


class TestTicTacToeAI(unittest.TestCase):
    def test_win_and_draw_detection(self):
        board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
        self.assertEqual(ttt.check_winner(board), "X")

        draw_board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertIsNone(ttt.check_winner(draw_board))
        self.assertTrue(ttt.is_board_full(draw_board))

    def test_medium_ai_blocks_immediate_threat(self):
        board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]
        move = ttt.choose_ai_move(board, "medium", ai_mark="O", human_mark="X")
        self.assertEqual(move, 2)

    def test_unbeatable_ai_takes_winning_move(self):
        board = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        move = ttt.choose_ai_move(board, "unbeatable", ai_mark="O", human_mark="X")
        self.assertEqual(move, 2)

    def test_minimax_never_loses_from_any_opening(self):
        """Exhaustively verify that Minimax AI (as O) never loses against any X line."""
        def simulate_human_turn(board):
            winner = ttt.check_winner(board)
            if winner == "X":
                return False
            if winner == "O" or ttt.is_board_full(board):
                return True
            for move in ttt.available_moves(board):
                board[move] = "X"
                if ttt.check_winner(board) == "X":
                    board[move] = " "
                    return False
                if not ttt.is_board_full(board):
                    ai_move = ttt.choose_ai_move(board, "unbeatable", "O", "X")
                    board[ai_move] = "O"
                    if not simulate_human_turn(board):
                        board[ai_move] = " "
                        board[move] = " "
                        return False
                    board[ai_move] = " "
                board[move] = " "
            return True

        self.assertTrue(simulate_human_turn(ttt.create_board()))

    def test_minimax_never_loses_as_first_player(self):
        """Verify that Minimax AI (as X) never loses against any O line."""
        def ai_turn(board):
            board = board[:]
            board[ttt.choose_ai_move(board, "unbeatable", "X", "O")] = "X"
            if ttt.check_winner(board) == "X" or ttt.is_board_full(board):
                return True
            for move in ttt.available_moves(board):
                reply = board[:]
                reply[move] = "O"
                if ttt.check_winner(reply) == "O" or not ai_turn(reply):
                    return False
            return True

        self.assertTrue(ai_turn(ttt.create_board()))

    def test_non_decimal_digit_input_is_rejected(self):
        with mock.patch("builtins.input", side_effect=["\u00b2", "5"]), mock.patch("builtins.print"):
            self.assertEqual(ttt.ask_human_move(ttt.create_board(), "You"), 4)


if __name__ == "__main__":
    unittest.main()
