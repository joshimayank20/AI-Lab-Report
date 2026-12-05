"""
Experiment 10 - Week 10 : Alpha-Beta Pruning
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To implement minimax with Alpha-Beta pruning on a game tree, showing the
evaluated leaves, the pruning decisions, the optimal value and the best move.

Representation
--------------
A game tree is a nested list; an int is a leaf (utility value).
The root is a MAX node; levels alternate MAX, MIN, MAX, ...

Algorithm
---------
ALPHA-BETA(node, alpha, beta, player):
1. Leaf -> return its utility.
2. MAX: value = -inf; for each child: value = max(value, child value);
   alpha = max(alpha, value); if alpha >= beta -> prune the remaining children.
3. MIN: value = +inf; for each child: value = min(value, child value);
   beta = min(beta, value); if alpha >= beta -> prune the remaining children.
4. Return value.  Initial call: ALPHA-BETA(root, -inf, +inf, MAX).
"""

import math

TREE = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]],
]


class Search:
    """Holds the statistics gathered during one alpha-beta run."""

    def __init__(self):
        self.evaluated = []     # leaf values in evaluation order
        self.pruned = []        # (node path, number of children skipped)
        self.best_child = {}    # node path -> index of the child that gave its value
        self.nodes_visited = 0

    def alpha_beta(self, node, path, alpha, beta, maximizing):
        label = "".join(map(str, path)) or "root"
        self.nodes_visited += 1
        if isinstance(node, int):
            self.evaluated.append(node)
            print(f"{'  ' * len(path)}leaf {node}")
            return node
        kind = "MAX" if maximizing else "MIN"
        print(f"{'  ' * len(path)}{kind} node [{label}]  alpha={fmt(alpha)} beta={fmt(beta)}")
        value = -math.inf if maximizing else math.inf
        for index, child in enumerate(node):
            child_value = self.alpha_beta(child, path + [index], alpha, beta, not maximizing)
            if (maximizing and child_value > value) or (not maximizing and child_value < value):
                value = child_value
                self.best_child[tuple(path)] = index
            if maximizing:
                alpha = max(alpha, value)
            else:
                beta = min(beta, value)
            if alpha >= beta:
                skipped = len(node) - index - 1
                if skipped:
                    self.pruned.append((label, skipped))
                    print(f"{'  ' * len(path)}PRUNE {skipped} remaining child(ren) of "
                          f"[{label}]  (alpha={fmt(alpha)} >= beta={fmt(beta)})")
                break
        print(f"{'  ' * len(path)}{kind} [{label}] returns {value}")
        return value


def fmt(number):
    return "-inf" if number == -math.inf else "+inf" if number == math.inf else str(number)


def principal_path(search, tree):
    """Follow the best-child links from the root down to a leaf."""
    path, node = [], tree
    while not isinstance(node, int):
        index = search.best_child[tuple(path)]
        path.append(index)
        node = node[index]
    return path, node


def main():
    print("=" * 50)
    print("        ALPHA-BETA PRUNING")
    print("=" * 50)
    print("Game tree:", TREE, "\n")
    search = Search()
    value = search.alpha_beta(TREE, [], -math.inf, math.inf, True)
    path, leaf = principal_path(search, TREE)
    print("\n" + "=" * 50)
    print("Optimal root value    :", value)
    print("Best move at the root : child", search.best_child[()], "(0 = left, 1 = right)")
    print("Optimal path (indices):", path, "-> leaf", leaf)
    print("Evaluated leaves      :", search.evaluated)
    print("Leaves evaluated      :", len(search.evaluated), "of 8")
    print("Pruned branches       :", [f"{n} child(ren) under [{p}]" for p, n in search.pruned])
    print("=" * 50)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
