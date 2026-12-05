"""
Experiment 7 - Week 7 : Unification in First Order Logic
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To implement unification of two first-order-logic expressions and display
the Most General Unifier (MGU), or report that unification fails.

Naming convention
-----------------
Variables start with a lower-case letter (x, y, z1); constants, predicates and
functions start with an upper-case letter (Riya, Apple, Eats, Father).
A compound term is written Name(arg1, arg2, ...).

Algorithm
---------
UNIFY(E1, E2, theta):
1. Apply theta to E1 and E2. If they are identical -> return theta.
2. If E1 is a variable -> bind it to E2 (FAILURE if E1 occurs in E2).
3. If E2 is a variable -> bind it to E1 (FAILURE if E2 occurs in E1).
4. If either is a constant, or the functor/predicate symbols or the number
   of arguments differ -> FAILURE.
5. Unify the arguments pairwise, threading theta through; any failure ->
   FAILURE.  The result is the MGU.
"""

FAILURE = None


def is_variable(term):
    return isinstance(term, str) and term[:1].islower()


def parse(text):
    """Parse 'Name(arg, ...)' into nested tuples ('Name', arg, ...)."""
    text = text.replace(" ", "")
    term, end = _parse_term(text, 0)
    if end != len(text):
        raise ValueError(f"unexpected text {text[end:]!r}")
    return term


def _parse_term(text, pos):
    start = pos
    while pos < len(text) and (text[pos].isalnum() or text[pos] == "_"):
        pos += 1
    name = text[start:pos]
    if not name:
        raise ValueError(f"expected a name at position {start}")
    if pos < len(text) and text[pos] == "(":
        args, pos = [], pos + 1
        while True:
            arg, pos = _parse_term(text, pos)
            args.append(arg)
            if pos < len(text) and text[pos] == ",":
                pos += 1
            elif pos < len(text) and text[pos] == ")":
                return (name, *args), pos + 1
            else:
                raise ValueError("missing ',' or ')'")
    return name, pos


def to_text(term):
    if isinstance(term, str):
        return term
    return f"{term[0]}({','.join(to_text(a) for a in term[1:])})"


def substitute(term, theta):
    """Apply substitution theta (dict) to a term, following binding chains."""
    if isinstance(term, str):
        return substitute(theta[term], theta) if term in theta else term
    return (term[0], *[substitute(a, theta) for a in term[1:]])


def occurs(var, term, theta):
    """Occurs check: does `var` appear inside `term` (under theta)?"""
    term = substitute(term, theta)
    if isinstance(term, str):
        return term == var
    return any(occurs(var, arg, theta) for arg in term[1:])


def unify(x, y, theta):
    """Return an extended substitution, or FAILURE."""
    if theta is FAILURE:
        return FAILURE
    x, y = substitute(x, theta), substitute(y, theta)
    if x == y:
        return theta
    if is_variable(x):
        return bind(x, y, theta)
    if is_variable(y):
        return bind(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return FAILURE
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is FAILURE:
                return FAILURE
        return theta
    return FAILURE                                   # clash of constants/shapes


def bind(var, term, theta):
    if occurs(var, term, theta):
        return FAILURE
    new_theta = dict(theta)
    new_theta[var] = term
    return new_theta


def run(first, second):
    """Unify two expression strings and print the outcome."""
    print("Expression 1:", first)
    print("Expression 2:", second)
    try:
        e1, e2 = parse(first), parse(second)
    except ValueError as error:
        print("Invalid expression:", error)
        return
    theta = unify(e1, e2, {})
    if theta is FAILURE:
        print("Unification Failed")
        return
    print("Unification Successful")
    print("Most General Unifier (MGU):")
    if not theta:
        print("  { }  (expressions already identical)")
    for var in theta:
        print(f"  {var} / {to_text(substitute(var, theta))}")
    print("Unified Expression:", to_text(substitute(e1, theta)))


def main():
    first = input("Enter first expression [Eats(x,Apple)]: ").strip() or "Eats(x,Apple)"
    second = input("Enter second expression [Eats(Riya,y)]: ").strip() or "Eats(Riya,y)"
    run(first, second)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
