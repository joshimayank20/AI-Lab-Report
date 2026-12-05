"""
Experiment 2 - Week 2 : 8-Puzzle using DFS and Iterative Deepening Search
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To solve the 8-puzzle with (a) Depth First Search and (b) Iterative
Deepening Search (IDS), after checking that the puzzle is solvable.

Representation
--------------
A state is a tuple of 9 numbers read row by row (3 x 3 matrix); 0 is the blank.

Algorithm - DFS
---------------
1. Push the initial state on a STACK and mark it visited.
2. Pop a state; if it is the goal, rebuild the path from the parent links.
3. Generate the legal blank moves (Right, Down, Left, Up).
4. Push every unvisited neighbour (recording its parent) and mark it visited.
5. If the STACK becomes empty there is no solution.

Algorithm - IDS
---------------
1. Start with depth limit 0.
2. Run depth-limited DFS (skipping states already on the current path).
3. If the goal is found return the path, else increase the limit by 1 and
   repeat from the initial state.
"""

GOAL_DEFAULT = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START_DEFAULT = (1, 2, 3, 0, 4, 6, 7, 5, 8)
MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]   # Right, Down, Left, Up


def neighbours(state):
    """Return all states reachable by sliding one tile into the blank."""
    blank = state.index(0)
    row, col = divmod(blank, 3)
    result = []
    for d_row, d_col in MOVES:
        new_row, new_col = row + d_row, col + d_col
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            target = new_row * 3 + new_col
            tiles = list(state)
            tiles[blank], tiles[target] = tiles[target], tiles[blank]
            result.append(tuple(tiles))
    return result


def is_solvable(state):
    """For a 3 x 3 board the inversion count (ignoring 0) must be even."""
    tiles = [t for t in state if t != 0]
    inversions = sum(
        1 for i in range(len(tiles)) for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )
    return inversions % 2 == 0


def parse_state(text):
    """Convert text such as '1 2 3 4 0 6 7 5 8' or '123406758' to a tuple."""
    digits = [int(c) for c in text if c.isdigit()]
    if sorted(digits) != list(range(9)):
        raise ValueError("enter each digit 0-8 exactly once")
    return tuple(digits)


def read_state(prompt, default):
    """Read a valid state; blank input selects `default`."""
    while True:
        text = input(f"{prompt} (9 digits, 0 = blank) [{''.join(map(str, default))}]: ").strip()
        if not text:
            return default
        try:
            return parse_state(text)
        except ValueError as error:
            print("Invalid state:", error)


def dfs(start, goal):
    """Graph-search DFS. Returns (path, statistics)."""
    stack = [start]
    parent = {start: None}
    expanded = 0
    max_stack = 1
    while stack:
        current = stack.pop()
        expanded += 1
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path, {"expanded": expanded, "generated": len(parent),
                          "max_stack": max_stack}
        for nxt in neighbours(current):
            if nxt not in parent:
                parent[nxt] = current
                stack.append(nxt)
        max_stack = max(max_stack, len(stack))
    return None, {"expanded": expanded, "generated": len(parent),
                  "max_stack": max_stack}


def depth_limited(state, goal, limit, path, stats):
    """Recursive DFS bounded by `limit`; avoids cycles along the current path."""
    stats["expanded"] += 1
    if state == goal:
        return path
    if limit == 0:
        return None
    for nxt in neighbours(state):
        if nxt not in path:
            found = depth_limited(nxt, goal, limit - 1, path + [nxt], stats)
            if found:
                return found
    return None


def ids(start, goal):
    """Iterative deepening. Returns (path, statistics)."""
    stats = {"expanded": 0, "final_depth": 0}
    limit = 0
    while True:
        print("Searching with depth limit =", limit)
        path = depth_limited(start, goal, limit, [start], stats)
        if path:
            stats["final_depth"] = limit
            return path, stats
        limit += 1


def show_state(state):
    for row in range(0, 9, 3):
        print(list(state[row:row + 3]))


def display_solution(path, stats, max_full=12):
    """Print the path (head and tail only if it is very long) and statistics."""
    print("\n========== SOLUTION ==========\n")
    indices = range(len(path))
    omitted = len(path) > max_full
    if omitted:
        indices = list(range(3)) + list(range(len(path) - 3, len(path)))
    for position, step in enumerate(indices):
        if omitted and position == 3:
            print(f"... {len(path) - 6} intermediate steps not printed ...\n")
        print("Step", step, ":")
        show_state(path[step])
        print()
    print("Path Cost       :", len(path) - 1)
    print("Number of States:", len(path))
    for key, value in stats.items():
        print(f"{key.replace('_', ' ').capitalize():<16}: {value}")


def main():
    print("8-Puzzle: DFS and IDS")
    start = read_state("Initial state", START_DEFAULT)
    goal = read_state("Goal state", GOAL_DEFAULT)
    if not is_solvable(start) or not is_solvable(goal):
        print("\nThe given puzzle is not solvable.")
    else:
        print("\n1. Depth First Search (DFS)\n2. Iterative Deepening Search (IDS)")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            print("\nSolving using DFS...")
            path, stats = dfs(start, goal)
            print("Time complexity : O(b^m) ; Space complexity : O(b*m)")
        elif choice == "2":
            print("\nSolving using IDS...\n")
            path, stats = ids(start, goal)
            print("Time complexity : O(b^d) ; Space complexity : O(b*d)")
        else:
            print("Invalid choice.")
            path = None
        if path:
            display_solution(path, stats)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
