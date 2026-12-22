# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 23 - Tic-Tac-Toe agent using Min-Max

# X is the AI (maximizing player) and O is the opponent (minimizing player).
# Run with --play to play against the AI yourself.

import random
import sys
from functools import lru_cache

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board):
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def moves(board):
    return [i for i, cell in enumerate(board) if cell == " "]


def put(board, i, player):
    return board[:i] + player + board[i + 1:]


@lru_cache(maxsize=None)      # remembers boards that are already solved
def minimax(board, player):
    # X win = 10, O win = -10, draw = 0.
    # Empty cells are added so that a quicker win gets a better score.
    w = winner(board)
    if w == "X":
        return 10 + board.count(" ")
    if w == "O":
        return -10 - board.count(" ")
    if not moves(board):
        return 0
    if player == "X":
        return max(minimax(put(board, i, "X"), "O") for i in moves(board))
    return min(minimax(put(board, i, "O"), "X") for i in moves(board))


def best_move(board, player="X"):
    other = "O" if player == "X" else "X"
    scores = {i: minimax(put(board, i, player), other) for i in moves(board)}
    choose = max if player == "X" else min
    return choose(scores, key=scores.get), scores


def show(board):
    for r in range(0, 9, 3):
        print("   " + " | ".join(board[r:r + 3]))
        if r < 6:
            print("  ---+---+---")


def play_game(o_player, first="X", verbose=False):
    board, player = " " * 9, first
    while not winner(board) and moves(board):
        i = best_move(board)[0] if player == "X" else o_player(board)
        board = put(board, i, player)
        if verbose:
            print(f"\n{player} plays cell {i + 1}")
            show(board)
        player = "O" if player == "X" else "X"
    return winner(board) or "Draw"


def human(board):
    while True:
        text = input("\nYour move (1-9): ").strip()
        if text.isdigit() and int(text) - 1 in moves(board):
            return int(text) - 1
        print("That cell is not available.")


def random_player(board):
    return random.choice(moves(board))


def main():
    if "--play" in sys.argv:
        print("You are O. Cells are numbered 1 to 9 from the top left.")
        print("Result:", play_game(human, verbose=True))
        return

    print("Choosing a move for X in this position:")
    board = "OX " " X " "O  "
    show(board)
    move, scores = best_move(board)
    print("Score of each cell:", {i + 1: s for i, s in scores.items()})
    print(f"Best move: cell {move + 1}")

    print("\nAI (X) against a perfect opponent (O):")
    print("Result:", play_game(lambda b: best_move(b, "O")[0], verbose=True))

    random.seed(1)
    results = {"X": 0, "O": 0, "Draw": 0}
    for game in range(500):
        results[play_game(random_player, first="XO"[game % 2])] += 1
    print("\n500 games against a random player:")
    print(f"  AI won {results['X']}, drawn {results['Draw']}, AI lost {results['O']}")


if __name__ == "__main__":
    main()
