"""
Experiment 9 - Week 9 : First Order Logic - Resolution
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To build a first-order-logic knowledge base in clause (CNF) form and prove a
query by resolution refutation.

Problem
-------
 1. John likes all kinds of food.                -> ~Food(x) v Likes(John, x)
 2. Apple and vegetables are food.               -> Food(Apple), Food(Vegetables)
 3. Anything anyone eats and is not killed by is food.
                                                 -> ~Eats(x, y) v Killed(x) v Food(y)
 4. Anil eats peanuts and is still alive.        -> Eats(Anil, Peanuts), Alive(Anil)
 5. Anyone who is alive is not killed (and the
    converse).                                   -> ~Alive(x) v ~Killed(x)
                                                    Killed(x) v Alive(x)
 Prove: John likes peanuts.   Negated query: ~Likes(John, Peanuts)

Naming convention: variables are lower-case, constants/predicates upper-case.
A literal is (negated, predicate, args); a clause is a tuple of literals.

Algorithm
---------
1. Convert the statements to CNF (done above) and add the negated query.
2. Repeat: pick two clauses with complementary literals, standardise their
   variables apart, unify the literals, and form the resolvent.
3. Discard tautologies and clauses already seen.
4. If the empty clause is derived -> contradiction -> query PROVED.
5. If no new clause can be produced -> query NOT proved.
The proof printed is the chain of resolution steps leading to the empty clause.
"""

import itertools

KB = [
    ((True, "Food", ("x",)), (False, "Likes", ("John", "x"))),
    ((False, "Food", ("Apple",)),),
    ((False, "Food", ("Vegetables",)),),
    ((True, "Eats", ("x", "y")), (False, "Killed", ("x",)), (False, "Food", ("y",))),
    ((False, "Eats", ("Anil", "Peanuts")),),
    ((False, "Alive", ("Anil",)),),
    ((True, "Alive", ("x",)), (True, "Killed", ("x",))),
    ((False, "Killed", ("x",)), (False, "Alive", ("x",))),
]
NEGATED_QUERY = ((True, "Likes", ("John", "Peanuts")),)
MAX_CLAUSES = 2000


def is_variable(term):
    return term[:1].islower()


def lookup(term, theta):
    while is_variable(term) and term in theta:
        term = theta[term]
    return term


def unify_args(args1, args2):
    """Unify two flat argument tuples; return substitution dict or None."""
    theta = {}
    for a, b in zip(args1, args2):
        a, b = lookup(a, theta), lookup(b, theta)
        if a == b:
            continue
        if is_variable(a):
            theta[a] = b
        elif is_variable(b):
            theta[b] = a
        else:
            return None
    return theta


def apply(literal, theta):
    negated, predicate, args = literal
    return negated, predicate, tuple(lookup(a, theta) for a in args)


def standardise(clause, tag):
    """Rename every variable of the clause by appending `tag`."""
    return tuple(
        (neg, pred, tuple(f"{a}{tag}" if is_variable(a) else a for a in args))
        for neg, pred, args in clause
    )


def canonical(clause):
    """Variable-renaming-independent key used to detect duplicate clauses."""
    names = {}
    literals = []
    for neg, pred, args in sorted(clause):
        renamed = []
        for a in args:
            if is_variable(a):
                names.setdefault(a, f"v{len(names)}")
                a = names[a]
            renamed.append(a)
        literals.append((neg, pred, tuple(renamed)))
    return tuple(sorted(set(literals)))


def is_tautology(clause):
    return any(l1[1:] == l2[1:] and l1[0] != l2[0]
               for l1 in clause for l2 in clause)


def resolvents(c1, c2, tag):
    """Yield (resolvent, theta) for every complementary pair of literals."""
    c1, c2 = standardise(c1, f"_{tag}a"), standardise(c2, f"_{tag}b")
    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1[2]) == len(l2[2]):
                theta = unify_args(l1[2], l2[2])
                if theta is None:
                    continue
                rest = [apply(l, theta) for k, l in enumerate(c1) if k != i]
                rest += [apply(l, theta) for k, l in enumerate(c2) if k != j]
                yield tuple(dict.fromkeys(rest)), theta


def literal_text(literal):
    negated, predicate, args = literal
    return ("¬" if negated else "") + f"{predicate}({', '.join(args)})"


def clause_text(clause):
    return " ∨ ".join(literal_text(l) for l in clause) if clause else "□ (empty clause)"


def resolution(kb, negated_query):
    """Return the list of clauses, with parent info, ending in the empty clause."""
    clauses = [(c, None) for c in list(kb) + [negated_query]]
    seen = {canonical(c) for c, _ in clauses}
    tag = itertools.count(1)
    index = 1
    while index < len(clauses) and len(clauses) < MAX_CLAUSES:
        for earlier in range(index):
            for clause, theta in resolvents(clauses[earlier][0], clauses[index][0], next(tag)):
                if is_tautology(clause) or canonical(clause) in seen:
                    continue
                seen.add(canonical(clause))
                clauses.append((clause, (earlier, index, theta)))
                if not clause:
                    return clauses
        index += 1
    return clauses


def proof_steps(clauses):
    """Collect, in order, the clauses used to derive the empty clause."""
    needed, stack = set(), [len(clauses) - 1]
    while stack:
        number = stack.pop()
        parents = clauses[number][1]
        if parents and number not in needed:
            needed.add(number)
            stack.extend(parents[:2])
    return sorted(needed)


def main():
    print("=" * 65)
    print("          FIRST ORDER LOGIC - RESOLUTION")
    print("=" * 65)
    print("\nKNOWLEDGE BASE (CNF)")
    for number, clause in enumerate(KB, 1):
        print(f"C{number}: {clause_text(clause)}")
    print(f"C{len(KB) + 1}: {clause_text(NEGATED_QUERY)}   <- negated query")

    clauses = resolution(KB, NEGATED_QUERY)
    proved = not clauses[-1][0]
    print("\n" + "=" * 65)
    print("          RESOLUTION PROOF")
    print("=" * 65)
    if proved:
        for number in proof_steps(clauses):
            first, second, theta = clauses[number][1]
            unifier = ", ".join(f"{k} = {v}" for k, v in theta.items()) or "none"
            print(f"\nC{number + 1}: resolve C{first + 1} and C{second + 1}")
            print(f"    unifier : {unifier}")
            print(f"    result  : {clause_text(clauses[number][0])}")
    print("\n" + "=" * 65)
    print("Clauses generated:", len(clauses) - len(KB) - 1)
    if proved:
        print("EMPTY CLAUSE DERIVED -> CONTRADICTION FOUND")
        print("QUERY PROVED: John likes peanuts.")
    else:
        print("Empty clause not derived: query NOT proved.")
    print("=" * 65)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
