# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 24 - Alpha-Beta Pruning compared with Min-Max

# alpha = best value MAX can already get, beta = best value MIN can already get.
# When alpha >= beta the remaining children cannot change the answer, so they are skipped.

import math
import time

# ---------- PART 1: A GIVEN GAME TREE ----------
# MAX at the root, MIN below it, and the leaf values
TREE = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]


def minimax(node, is_max, visited):
    if isinstance(node, int):
        visited.append(node)
        return node
    values = [minimax(child, not is_max, visited) for child in node]
    return max(values) if is_max else min(values)


def alphabeta(node, is_max, visited, alpha=-math.inf, beta=math.inf):
    if isinstance(node, int):
        visited.append(node)
        return node
    best = -math.inf if is_max else math.inf
    for i, child in enumerate(node):
        value = alphabeta(child, not is_max, visited, alpha, beta)
        if is_max:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            if node[i + 1:]:
                print(f"    alpha={alpha}, beta={beta}: pruned {node[i + 1:]}")
            break
    return best


# ---------- PART 2: TIC-TAC-TOE ----------
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def result(board):
    # 1 if X won, -1 if O won, 0 for a draw, None if the game is not over
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return 1 if board[a] == "X" else -1
    return None if " " in board else 0


def search(board, player, prune, counter, alpha=-math.inf, beta=math.inf):
    counter[0] += 1
    r = result(board)
    if r is not None:
        return r
    best = -math.inf if player == "X" else math.inf
    for i in range(9):
        if board[i] != " ":
            continue
        board[i] = player
        value = search(board, "O" if player == "X" else "X", prune, counter, alpha, beta)
        board[i] = " "
        if player == "X":
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if prune and alpha >= beta:
            break
    return best


def main():
    print("Part 1: game tree", TREE)
    seen = []
    print(f"  Min-Max    : value = {minimax(TREE, True, seen)}, leaves checked = {len(seen)} {seen}")
    seen = []
    print("  Alpha-Beta :")
    value = alphabeta(TREE, True, seen)
    print(f"               value = {value}, leaves checked = {len(seen)} {seen}")

    print("\nPart 2: complete Tic-Tac-Toe tree from the empty board")
    nodes = {}
    for name, prune in [("Min-Max", False), ("Alpha-Beta", True)]:
        counter = [0]
        start = time.perf_counter()
        value = search([" "] * 9, "X", prune, counter)
        seconds = time.perf_counter() - start
        nodes[name] = counter[0]
        print(f"  {name:<11}: value = {value} (draw), nodes = {counter[0]:>6}, time = {seconds:.2f} s")
    saved = 100 * (1 - nodes["Alpha-Beta"] / nodes["Min-Max"])
    print(f"  Same answer with {saved:.1f}% fewer nodes")


if __name__ == "__main__":
    main()
