"""Practical 16: Semantic network represented as a graph and forward chaining."""

FACTS = {
    ("Tweety", "is_a", "Bird"),
    ("Bird", "can", "Fly"),
    ("Penguin", "is_a", "Bird"),
    ("Penguin", "cannot", "Fly"),
    ("Pingu", "is_a", "Penguin"),
}

RULES = [
    # If X is an instance of a class and the class has a property, infer the property for X.
    ("inherit_property",)
]

def forward_chain(facts):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        new_facts = set()
        for subject, relation, obj in facts:
            if relation == "is_a":
                for parent, prop, value in facts:
                    if subject == parent and prop not in {"is_a"}:
                        new_facts.add((subject, prop, value))
        # Transitive class membership: X is_a Y and Y is_a Z => X is_a Z.
        for subject, relation, parent in facts:
            if relation == "is_a":
                for parent2, relation2, grandparent in facts:
                    if parent == parent2 and relation2 == "is_a":
                        new_facts.add((subject, "is_a", grandparent))
        new_facts -= facts
        if new_facts:
            facts |= new_facts
            changed = True
    return facts

if __name__ == "__main__":
    print("Initial semantic network:")
    for fact in sorted(FACTS):
        print(fact)
    inferred = forward_chain(FACTS)
    print("\nFacts after forward chaining:")
    for fact in sorted(inferred):
        print(fact)
