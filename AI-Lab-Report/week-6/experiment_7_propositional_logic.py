"""
Experiment 6 - Week 6 : Propositional-Logic Knowledge Base and Entailment
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To create a knowledge base (KB) in propositional logic and decide, by
truth-table enumeration, whether a query is entailed by the KB (KB |= query).

Syntax accepted (symbols start with an upper-case letter)
---------------------------------------------------------
    ~  not      ^ or &  and      v or |  or      =>  implies      <=>  iff
    Example: (P => Q) ^ P

Algorithm
---------
1. Read the KB and the query; extract all propositional symbols.
2. Enumerate every True/False assignment (model) of the symbols.
3. Evaluate the KB and the query in each model.
4. If some model makes the KB True and the query False, KB does not
   entail the query; otherwise KB entails the query.

Expressions are parsed with a small recursive-descent parser (no eval()).
Precedence (high -> low): ~ , ^ , v , => , <=>
"""

import itertools
import re

TOKEN_RE = re.compile(r"\s*(<=>|=>|[()~^&|]|v(?![A-Za-z0-9_])|[A-Z][A-Za-z0-9_]*)")


def tokenize(text):
    """Split the formula into tokens, rejecting unknown characters."""
    tokens, position = [], 0
    text = text.strip()
    while position < len(text):
        match = TOKEN_RE.match(text, position)
        if not match:
            raise ValueError(f"unexpected character {text[position]!r} at position {position}")
        tokens.append(match.group(1))
        position = match.end()
        while position < len(text) and text[position].isspace():
            position += 1
    return tokens


class Parser:
    """Recursive-descent parser producing a nested-tuple syntax tree."""

    def __init__(self, tokens):
        self.tokens, self.index = tokens, 0

    def peek(self):
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def take(self):
        token = self.peek()
        self.index += 1
        return token

    def parse(self):
        tree = self.iff()
        if self.peek() is not None:
            raise ValueError(f"unexpected token {self.peek()!r}")
        return tree

    def iff(self):
        left = self.implies()
        while self.peek() == "<=>":
            self.take()
            left = ("iff", left, self.implies())
        return left

    def implies(self):
        left = self.disjunction()
        if self.peek() == "=>":                  # right associative
            self.take()
            return ("implies", left, self.implies())
        return left

    def disjunction(self):
        left = self.conjunction()
        while self.peek() in ("v", "|"):
            self.take()
            left = ("or", left, self.conjunction())
        return left

    def conjunction(self):
        left = self.negation()
        while self.peek() in ("^", "&"):
            self.take()
            left = ("and", left, self.negation())
        return left

    def negation(self):
        if self.peek() == "~":
            self.take()
            return ("not", self.negation())
        return self.atom()

    def atom(self):
        token = self.take()
        if token == "(":
            tree = self.iff()
            if self.take() != ")":
                raise ValueError("missing closing parenthesis")
            return tree
        if token is None or not token[0].isupper():
            raise ValueError(f"unexpected token {token!r}")
        return ("sym", token)


def parse(text):
    return Parser(tokenize(text)).parse()


def symbols_of(tree, found=None):
    """Collect the propositional symbols of a syntax tree."""
    found = set() if found is None else found
    if tree[0] == "sym":
        found.add(tree[1])
    else:
        for child in tree[1:]:
            symbols_of(child, found)
    return found


def evaluate(tree, model):
    """Truth value of `tree` in `model` (dict symbol -> bool)."""
    kind = tree[0]
    if kind == "sym":
        return model[tree[1]]
    if kind == "not":
        return not evaluate(tree[1], model)
    left, right = evaluate(tree[1], model), evaluate(tree[2], model)
    return {"and": left and right, "or": left or right,
            "implies": (not left) or right, "iff": left == right}[kind]


def tt_entails(kb_text, query_text):
    """Print the truth table and return True if KB |= query."""
    kb, query = parse(kb_text), parse(query_text)
    symbols = sorted(symbols_of(kb) | symbols_of(query))
    print("=" * 60)
    print("            TRUTH TABLE ENTAILMENT")
    print("=" * 60)
    print("Knowledge Base:", kb_text)
    print("Query         :", query_text)
    print("Symbols       :", ", ".join(symbols))
    print("-" * 60)
    print("".join(f"{s:^8}" for s in symbols) + f"{'KB':^8}{'QUERY':^8}")
    print("-" * 60)
    entails, models = True, 0
    for values in itertools.product([True, False], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        kb_value, query_value = evaluate(kb, model), evaluate(query, model)
        print("".join(f"{str(model[s]):^8}" for s in symbols)
              + f"{str(kb_value):^8}{str(query_value):^8}")
        if kb_value:
            models += 1
            entails = entails and query_value
    print("-" * 60)
    print(f"Models in which KB is True: {models}")
    return entails


def main():
    kb_text = input("Enter Knowledge Base [(P => Q) ^ P]: ").strip() or "(P => Q) ^ P"
    query_text = input("Enter Query [Q]: ").strip() or "Q"
    try:
        entails = tt_entails(kb_text, query_text)
    except (ValueError, KeyError) as error:
        print("Invalid expression:", error)
        return
    print("\nRESULT:")
    print("KB ENTAILS QUERY   (KB |= QUERY)" if entails
          else "KB DOES NOT ENTAIL QUERY   (KB |/= QUERY)")
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
