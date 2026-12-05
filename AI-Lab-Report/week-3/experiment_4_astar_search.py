"""
Experiment 3 - Week 3 : A* Search Algorithm (8-Puzzle)
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To solve the 8-puzzle using A* search with the Manhattan-distance heuristic.

Algorithm
---------
1. g(n) = path cost from the start; h(n) = sum of Manhattan distances of all
   tiles from their goal positions; f(n) = g(n) + h(n).
2. Put the start state in a priority queue (min-heap) ordered by f(n).
3. Remove the state with the lowest f(n); skip it if already expanded.
4. Display g, h, f. If it is the goal, print the number of moves and stop.
5. Generate the neighbours, compute their g, h, f and push them.
6. Repeat until the goal is reached or the queue is empty (no solution).
"""

import heapq

START_DEFAULT = "283164075"
GOAL_DEFAULT = "123804765"


def manhattan(state, goal_positions):
    """Total Manhattan distance of all tiles (blank excluded)."""
    total = 0
    for index, tile in enumerate(state):
        if tile != "0":
            goal_index = goal_positions[tile]
            total += abs(index // 3 - goal_index // 3)
            total += abs(index % 3 - goal_index % 3)
    return total


def neighbours(state):
    """Return all states obtained by moving the blank one step."""
    blank = state.index("0")
    row, col = divmod(blank, 3)
    result = []
    for d_row, d_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_row, new_col = row + d_row, col + d_col
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            target = new_row * 3 + new_col
            tiles = list(state)
            tiles[blank], tiles[target] = tiles[target], tiles[blank]
            result.append("".join(tiles))
    return result


def is_solvable(state):
    """Inversion-parity test for the 3 x 3 puzzle."""
    tiles = [t for t in state if t != "0"]
    inversions = sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles))
                     if tiles[i] > tiles[j])
    return inversions % 2 == 0


def display(state):
    for row in range(0, 9, 3):
        print(state[row], state[row + 1], state[row + 2])


def read_state(prompt, default):
    """Read nine distinct digits 0-8; blank input selects `default`."""
    while True:
        text = input(f"{prompt} [{default}]: ").strip().replace(" ", "")
        if not text:
            return default
        if len(text) == 9 and sorted(text) == list("012345678"):
            return text
        print("Invalid state: enter each digit 0-8 exactly once.")


def astar(start, goal):
    """Run A*, printing every expansion. Returns the solution path or None."""
    goal_positions = {tile: i for i, tile in enumerate(goal)}
    counter = 0                               # tie-breaker for equal f values
    h0 = manhattan(start, goal_positions)
    frontier = [(h0, 0, counter, start)]
    parent = {start: None}
    best_g = {start: 0}
    expanded = set()
    iteration = 0
    while frontier:
        f, g, _, state = heapq.heappop(frontier)
        if state in expanded:
            continue
        expanded.add(state)
        iteration += 1
        print(f"\nIteration: {iteration}")
        display(state)
        print("G(n) =", g)
        print("H(n) =", f - g)
        print("F(n) = G(n) + H(n) =", f)
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for nxt in neighbours(state):
            new_g = g + 1
            if nxt not in best_g or new_g < best_g[nxt]:
                best_g[nxt] = new_g
                parent[nxt] = state
                counter += 1
                new_f = new_g + manhattan(nxt, goal_positions)
                heapq.heappush(frontier, (new_f, new_g, counter, nxt))
    return None


def main():
    print("8-Puzzle using A* Algorithm")
    print("Enter 0 for the blank space")
    start = read_state("Enter initial state", START_DEFAULT)
    goal = read_state("Enter goal state", GOAL_DEFAULT)
    if is_solvable(start) != is_solvable(goal):
        print("\nNo solution exists (the two states have different parity).")
    else:
        path = astar(start, goal)
        print("\nGoal Reached")
        print("Total Moves:", len(path) - 1)
        print("\nSolution path:")
        for step, state in enumerate(path):
            print(f"Step {step}: {state[:3]} {state[3:6]} {state[6:]}")
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
