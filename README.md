# Tic-Tac-Toe AI (Python)

A clean Python command-line **Tic-Tac-Toe** game featuring three AI difficulty levels (including an **unbeatable Minimax AI**) plus a local 2-player mode and session scoreboard.

## Features

- **4 Play Modes**:
  1. Easy AI (random moves)
  2. Medium AI (wins when possible, blocks obvious threats)
  3. Unbeatable AI (depth-aware Minimax algorithm)
  4. 2-Player pass-and-play
- Choose to play first (`X`) or second (`O`)
- Clear 1–9 grid numbering on empty cells
- Session scoreboard across consecutive rounds
- Zero external dependencies

## How to Run

Requires **Python 3.8+**.

```bash
python tic_tac_toe.py
```

## Running Tests

Includes an exhaustive game-tree test proving the Minimax AI never loses:

```bash
python -m unittest test_tic_tac_toe.py
```

## Project Structure

```text
tic-tac-toe-ai-python/
├── tic_tac_toe.py       # Game loop, board helpers, and Minimax AI
├── test_tic_tac_toe.py  # Unit tests including full Minimax tree check
├── .gitignore
├── LICENSE
└── README.md
```

## What I Learned

- Implementing recursive Minimax search for zero-sum turn-based games
- Using depth penalties (`10 - depth`) so AI wins quickly and delays losses
- Validating user moves cleanly and writing automated game-tree tests

## License

MIT License — see [LICENSE](LICENSE).
