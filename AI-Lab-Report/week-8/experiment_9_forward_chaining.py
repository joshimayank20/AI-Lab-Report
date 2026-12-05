"""
Experiment 8 - Week 8 : First Order Logic - Forward Reasoning (Forward Chaining)
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To build a first-order-logic knowledge base of facts and definite-clause
rules and prove a query by forward chaining.

Problem
-------
"As per the law, it is a crime for an American to sell weapons to hostile
nations. Country A, an enemy of America, has some missiles, and all the
missiles were sold to it by Robert, who is an American citizen."
Prove: Robert is a criminal.

Naming convention: variables are lower-case (p, q, x); constants and
predicates are upper-case-initial (Robert, America, Missile).

Algorithm
---------
1. Initialise the KB with the known facts; read the query.
2. If the query is already a fact -> proved.
3. REPEAT: for every rule, find every substitution (using unification)
   that satisfies all its premises with the known facts; apply it to the
   conclusion; if the new fact is unknown add it to the set of new facts.
4. If a new fact unifies with the query -> proved.
5. Add the new facts to the KB; stop with 'not proved' when nothing new
   was produced.
"""

import itertools

FACTS = [
    ("American", "Robert"),
    ("Enemy", "A", "America"),
    ("Owns", "A", "T1"),
    ("Missile", "T1"),
]
RULES = [
    ([("American", "p"), ("Weapon", "q"), ("Sells", "p", "q", "r"), ("Hostile", "r")],
     ("Criminal", "p")),
    ([("Missile", "x"), ("Owns", "A", "x")], ("Sells", "Robert", "x", "A")),
    ([("Missile", "x")], ("Weapon", "x")),
    ([("Enemy", "x", "America")], ("Hostile", "x")),
]
QUERY = ("Criminal", "Robert")
FAIL = None


def is_variable(term):
    return isinstance(term, str) and term[:1].islower()


def substitute(theta, expr):
    """Apply substitution to a variable, constant or atom."""
    if isinstance(expr, tuple):
        return tuple(substitute(theta, e) for e in expr)
    if is_variable(expr) and expr in theta:
        return substitute(theta, theta[expr])
    return expr


def unify(x, y, theta):
    """Unify two atoms/terms under theta; returns new theta or FAIL."""
    if theta is FAIL:
        return FAIL
    x, y = substitute(theta, x), substitute(theta, y)
    if x == y:
        return theta
    if is_variable(x):
        return {**theta, x: y}
    if is_variable(y):
        return {**theta, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):                    # first element = predicate name
            theta = unify(a, b, theta)
            if theta is FAIL:
                return FAIL
        return theta
    return FAIL


def rename_rule(rule, number):
    """Standardise variables apart so that rules never share variable names."""
    def rename(expr):
        if isinstance(expr, tuple):
            return tuple(rename(e) for e in expr)
        return f"{expr}_{number}" if is_variable(expr) else expr
    premises, conclusion = rule
    return [rename(p) for p in premises], rename(conclusion)


def match_premises(premises, facts, theta):
    """Yield every substitution that satisfies all premises."""
    if not premises:
        yield theta
        return
    first = substitute(theta, premises[0])
    for fact in sorted(facts):
        new_theta = unify(first, fact, theta)
        if new_theta is not FAIL:
            yield from match_premises(premises[1:], facts, new_theta)


def atom_text(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"


def rule_text(rule):
    premises, conclusion = rule
    return " ∧ ".join(atom_text(p) for p in premises) + " ⇒ " + atom_text(conclusion)


def forward_chain(facts, rules, query):
    """Return (proved, substitution). Prints each newly inferred fact."""
    known = set(facts)
    counter = itertools.count(1)
    if query in known:
        return True, {}
    iteration = 1
    while True:
        print(f"Iteration {iteration}")
        new_facts = []
        for rule in rules:
            premises, conclusion = rename_rule(rule, next(counter))
            for theta in match_premises(premises, known, {}):
                fact = substitute(theta, conclusion)
                if fact not in known and fact not in new_facts:
                    new_facts.append(fact)
                    print("  Inferred:", atom_text(fact))
        if not new_facts:
            return False, None
        known.update(new_facts)
        for fact in new_facts:
            theta = unify(fact, query, {})
            if theta is not FAIL:
                return True, theta
        iteration += 1


def main():
    print("KNOWLEDGE BASE (FOL REPRESENTATION)")
    print("Facts:")
    for fact in FACTS:
        print("  ", atom_text(fact))
    print("Rules:")
    for rule in RULES:
        print("  ", rule_text(rule))
    print("\nTO PROVE:", atom_text(QUERY), "\n")
    print("FORWARD CHAINING PROOF")
    proved, theta = forward_chain(FACTS, RULES, QUERY)
    print("\nRESULT")
    if proved:
        print(f"Query {atom_text(QUERY)} is PROVED. (Substitution: {theta})")
    else:
        print(f"Query {atom_text(QUERY)} CANNOT be proved.")
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
