"""
Experiment 5 - Week 5 : Simulated Annealing for the 8-Queens Problem
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To solve the 8-Queens problem using Simulated Annealing.

Algorithm
---------
1. Generate a random board (one queen per column); cost = attacking pairs.
2. Set temperature T = 100 and cooling factor alpha = 0.99.
3. While T > 0.01 and cost != 0:
   a. pick a random column and move its queen to a random row (neighbour);
   b. delta = current cost - neighbour cost;
   c. if delta > 0 accept the neighbour;
      otherwise accept it with probability e^(delta / T);
   d. cool down: T = alpha * T.
4. Print the final board, cost and whether a solution was found.
"""

import math
import random

N = 8
SEED = 3                   # fixed seed -> reproducible demonstration
INITIAL_TEMPERATURE = 100.0
COOLING = 0.99
MIN_TEMPERATURE = 0.01
REPORT_EVERY = 100


def attacking_pairs(board):
    pairs = 0
    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                pairs += 1
    return pairs


def print_board(board):
    for row in range(N):
        print(" ".join("Q" if board[col] == row else "." for col in range(N)))


def simulated_annealing(rng):
    board = [rng.randrange(N) for _ in range(N)]
    cost = attacking_pairs(board)
    temperature = INITIAL_TEMPERATURE
    print("Initial Board:")
    print_board(board)
    print("Initial Cost:", cost)
    steps = 0
    while temperature > MIN_TEMPERATURE and cost != 0:
        neighbour = board.copy()
        neighbour[rng.randrange(N)] = rng.randrange(N)
        neighbour_cost = attacking_pairs(neighbour)
        delta = cost - neighbour_cost
        if delta > 0 or rng.random() < math.exp(delta / temperature):
            board, cost = neighbour, neighbour_cost
        temperature *= COOLING
        steps += 1
        if steps % REPORT_EVERY == 0 or cost == 0:
            print(f"\nStep: {steps}")
            print(f"Temperature: {temperature:.4f}")
            print(f"Current Cost: {cost}")
    return board, cost, steps


def main():
    rng = random.Random(SEED)
    print("=" * 45)
    print("    8-QUEENS SIMULATED ANNEALING")
    print("=" * 45)
    board, cost, steps = simulated_annealing(rng)
    print("\n" + "=" * 45)
    print("SOLUTION FOUND" if cost == 0 else "SOLUTION NOT FOUND")
    print("=" * 45)
    print("Final Chessboard:")
    print_board(board)
    print("Final Cost :", cost)
    print("Total Steps:", steps)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
