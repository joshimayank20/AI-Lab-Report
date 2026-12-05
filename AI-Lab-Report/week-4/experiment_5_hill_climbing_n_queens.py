"""
Experiment 4 - Week 4 : Hill Climbing Search for N-Queens (N = 4)
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To solve the 4-Queens problem using steepest-ascent Hill Climbing, with
random restarts to escape local minima.

Representation
--------------
board[col] = row of the queen in column `col` (one queen per column).
cost = number of attacking pairs (same row or same diagonal).

Algorithm
---------
1. Place one queen in every column at a random row; compute the cost.
2. While cost != 0: generate all neighbours (move one queen to another row of
   its column) and pick the one with the minimum cost.
3. If it is better than the current board, move to it.
4. Otherwise a local minimum has been reached: generate a new random board
   (random restart) and continue.
5. Display the solution board, its cost and the numbers of steps / restarts.
"""

import random

N = 4
SEED = 7            # fixed seed so that the demonstration is reproducible
MAX_RESTARTS = 100


def attacking_pairs(board):
    """Number of pairs of queens that attack each other."""
    pairs = 0
    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                pairs += 1
    return pairs


def print_board(board):
    for row in range(N):
        print(" ".join("Q" if board[col] == row else "." for col in range(N)))


def best_neighbour(board):
    """Return (cost, board) of the lowest-cost neighbouring state."""
    best = None
    for col in range(N):
        for row in range(N):
            if board[col] != row:
                candidate = board.copy()
                candidate[col] = row
                cost = attacking_pairs(candidate)
                if best is None or cost < best[0]:
                    best = (cost, candidate)
    return best


def hill_climbing(rng):
    """Steepest-ascent hill climbing with random restarts."""
    steps = restarts = 0
    board = [rng.randrange(N) for _ in range(N)]
    cost = attacking_pairs(board)
    print("Initial Board:")
    print_board(board)
    print("Initial Cost:", cost)
    while cost != 0 and restarts <= MAX_RESTARTS:
        neighbour_cost, neighbour = best_neighbour(board)
        if neighbour_cost < cost:
            board, cost = neighbour, neighbour_cost
            steps += 1
            print(f"\nStep {steps}  (cost = {cost})")
            print_board(board)
        else:
            restarts += 1
            print(f"\nLocal minimum (cost = {cost}). Random restart #{restarts}")
            board = [rng.randrange(N) for _ in range(N)]
            cost = attacking_pairs(board)
            print_board(board)
            print("New cost:", cost)
    return board, cost, steps, restarts


def main():
    rng = random.Random(SEED)
    print("=" * 40)
    print("      4-QUEENS HILL CLIMBING")
    print("=" * 40)
    board, cost, steps, restarts = hill_climbing(rng)
    print("\n" + "=" * 40)
    print("GOAL STATE REACHED" if cost == 0 else "NO SOLUTION FOUND")
    print("=" * 40)
    print("Final board:")
    print_board(board)
    print("Final cost :", cost)
    print("Steps      :", steps)
    print("Restarts   :", restarts)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
