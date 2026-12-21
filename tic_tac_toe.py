"""
Tic-Tac-Toe with Minimax AI
Play against Easy, Medium, or Unbeatable (Minimax) AI, or 2-player local mode.
"""

import random
from typing import List, Optional, Tuple

WIN_LINES: Tuple[Tuple[int, int, int], ...] = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def create_board() -> List[str]:
    """Return an empty 9-cell board."""
    return [" " for _ in range(9)]


def available_moves(board: List[str]) -> List[int]:
    """Return indices (0-8) of empty cells."""
    return [i for i, cell in enumerate(board) if cell == " "]


def check_winner(board: List[str]) -> Optional[str]:
    """Return 'X' or 'O' if someone won, otherwise None."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_board_full(board: List[str]) -> bool:
    """Return True when no empty cells remain."""
    return " " not in board


def minimax(
    board: List[str], depth: int, is_maximizing: bool, ai_mark: str, human_mark: str
) -> int:
    """Compute optimal score using depth-aware Minimax."""
    winner = check_winner(board)
    if winner == ai_mark:
        return 10 - depth
    if winner == human_mark:
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best = -100
        for move in available_moves(board):
            board[move] = ai_mark
            score = minimax(board, depth + 1, False, ai_mark, human_mark)
            board[move] = " "
            if score > best:
                best = score
        return best

    best = 100
    for move in available_moves(board):
        board[move] = human_mark
        score = minimax(board, depth + 1, True, ai_mark, human_mark)
        board[move] = " "
        if score < best:
            best = score
    return best


def find_immediate_winning_move(board: List[str], mark: str) -> Optional[int]:
    """Return a move index that immediately wins for mark, or None."""
    for move in available_moves(board):
        board[move] = mark
        won = check_winner(board) == mark
        board[move] = " "
        if won:
            return move
    return None


def choose_ai_move(
    board: List[str], difficulty: str, ai_mark: str, human_mark: str
) -> int:
    """Choose an AI move based on difficulty: easy, medium, or unbeatable."""
    moves = available_moves(board)
    if not moves:
        raise ValueError("No valid moves remaining.")

    if difficulty == "easy":
        return random.choice(moves)

    if difficulty == "medium":
        win_now = find_immediate_winning_move(board, ai_mark)
        if win_now is not None:
            return win_now
        block_now = find_immediate_winning_move(board, human_mark)
        if block_now is not None:
            return block_now
        if 4 in moves:
            return 4
        return random.choice(moves)

    # Unbeatable (Minimax). Take center immediately on empty board to stay snappy.
    if len(moves) == 9:
        return 4

    best_score = -100
    best_moves: List[int] = []
    for move in moves:
        board[move] = ai_mark
        score = minimax(board, 0, False, ai_mark, human_mark)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_moves = [move]
        elif score == best_score:
            best_moves.append(move)
    return random.choice(best_moves)


def render_board(board: List[str]) -> None:
    """Print the 3x3 board alongside a 1-9 position guide."""
    def cell(idx: int) -> str:
        return board[idx] if board[idx] != " " else str(idx + 1)

    print()
    for row in range(3):
        base = row * 3
        print(f"   {cell(base)} | {cell(base + 1)} | {cell(base + 2)}")
        if row < 2:
            print("  ---+---+---")
    print()


def ask_human_move(board: List[str], player_label: str) -> int:
    """Prompt until the human enters an empty 1-9 square."""
    valid = available_moves(board)
    while True:
        raw = input(f"{player_label}, choose position (1-9): ").strip()
        if not raw.isdecimal():
            print("Please enter a number from 1 to 9.")
            continue
        pos = int(raw) - 1
        if pos not in range(9):
            print("Position must be between 1 and 9.")
            continue
        if pos not in valid:
            print("That square is already taken. Pick another.")
            continue
        return pos


def play_round(mode: str, difficulty: str, human_mark: str) -> Optional[str]:
    """Play one round and return 'X', 'O', or 'DRAW'."""
    board = create_board()
    ai_mark = "O" if human_mark == "X" else "X"
    current = "X"

    while True:
        render_board(board)
        if mode == "pvp" or current == human_mark:
            label = f"Player {current}" if mode == "pvp" else f"You ({current})"
            move = ask_human_move(board, label)
        else:
            move = choose_ai_move(board, difficulty, ai_mark, human_mark)
            print(f"AI ({ai_mark}) plays square {move + 1}.")

        board[move] = current
        winner = check_winner(board)
        if winner is not None:
            render_board(board)
            return winner
        if is_board_full(board):
            render_board(board)
            return "DRAW"

        current = "O" if current == "X" else "X"


def print_scoreboard(scores: dict, mode: str) -> None:
    """Display session statistics."""
    print("\n--- Scoreboard ---")
    if mode == "pvp":
        print(f"Player X: {scores['X']}  |  Player O: {scores['O']}  |  Draws: {scores['DRAW']}")
    else:
        print(f"You: {scores['HUMAN']}  |  AI: {scores['AI']}  |  Draws: {scores['DRAW']}")


def main() -> None:
    """Interactive menu loop for Tic-Tac-Toe."""
    print("=== Tic-Tac-Toe AI ===")

    while True:
        print("\nSelect Mode:")
        print("1. Single Player vs Easy AI")
        print("2. Single Player vs Medium AI")
        print("3. Single Player vs Unbeatable AI (Minimax)")
        print("4. Two Players (Local)")
        print("0. Exit")

        choice = input("\nEnter choice: ").strip()
        if choice == "0":
            print("Thanks for playing!")
            break

        mode_map = {
            "1": ("ai", "easy"),
            "2": ("ai", "medium"),
            "3": ("ai", "unbeatable"),
            "4": ("pvp", ""),
        }
        if choice not in mode_map:
            print("Please select an option from 0 to 4.")
            continue

        mode, difficulty = mode_map[choice]
        human_mark = "X"
        if mode == "ai":
            pick = input("Play as X (first) or O (second)? [X/o]: ").strip().upper()
            human_mark = "O" if pick == "O" else "X"

        scores = {"X": 0, "O": 0, "HUMAN": 0, "AI": 0, "DRAW": 0}

        while True:
            result = play_round(mode, difficulty, human_mark)
            if result == "DRAW":
                print("Result: It's a draw!")
                scores["DRAW"] += 1
            elif mode == "pvp":
                print(f"Result: Player {result} wins!")
                scores[result] += 1
            elif result == human_mark:
                print("Result: You win!")
                scores["HUMAN"] += 1
            else:
                print("Result: AI wins!")
                scores["AI"] += 1

            print_scoreboard(scores, mode)
            again = input("\nPlay another round in this mode? [Y/n]: ").strip().lower()
            if again in ("n", "no"):
                break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing!")
