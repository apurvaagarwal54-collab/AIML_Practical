"""Practical 15: Basic first-order term unification and propositional resolution."""

def is_variable(term):
    return isinstance(term, str) and term[:1].islower()

def walk(term, substitution):
    while isinstance(term, str) and term in substitution:
        term = substitution[term]
    return term

def unify(x, y, substitution=None):
    if substitution is None:
        substitution = {}
    x, y = walk(x, substitution), walk(y, substitution)
    if x == y:
        return substitution
    if is_variable(x):
        substitution[x] = y
        return substitution
    if is_variable(y):
        substitution[y] = x
        return substitution
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x[0] == y[0]:
        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)
            if substitution is None:
                return None
        return substitution
    return None

def resolve(clause1, clause2):
    """Resolve clauses represented as sets of signed strings, e.g. {'P', '~Q'}."""
    resolvents = []
    for literal in clause1:
        complement = literal[1:] if literal.startswith("~") else "~" + literal
        if complement in clause2:
            resolvents.append((clause1 - {literal}) | (clause2 - {complement}))
    return resolvents

if __name__ == "__main__":
    print("Unification example: Knows(x, John) with Knows(Mary, y)")
    print("Substitution:", unify(("Knows", "x", "John"), ("Knows", "Mary", "y")))
    # Knowledge base: (P OR Q), (~P), (~Q). Resolving P with ~P yields Q;
    # resolving Q with ~Q yields the empty clause, proving contradiction.
    c1, c2, c3 = {"P", "Q"}, {"~P"}, {"~Q"}
    first = resolve(c1, c2)[0]
    second = resolve(first, c3)[0]
    print("First resolvent:", first)
    print("Final resolvent:", second, "(empty clause means contradiction)")
