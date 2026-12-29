"""Practical 13: Represent Blocks World and validate stacking states."""
from dataclasses import dataclass
from typing import Dict, List, Set

@dataclass
class BlocksWorld:
    # on[block] = support block; None means the block is on the table.
    on: Dict[str, str | None]

    def validate(self):
        errors: List[str] = []
        blocks = set(self.on)

        for block, support in self.on.items():
            if support == block:
                errors.append(f"{block} cannot be on itself.")
            elif support is not None and support not in blocks:
                errors.append(f"{block} is on unknown block {support}.")

        supports = [s for s in self.on.values() if s is not None]
        if len(supports) != len(set(supports)):
            errors.append("A block has more than one block directly on it.")

        for start in blocks:
            seen: Set[str] = set()
            current = start
            while current is not None and current in self.on:
                if current in seen:
                    errors.append(f"Cycle detected involving {current}.")
                    break
                seen.add(current)
                current = self.on[current]

        return not errors, errors

    def clear_blocks(self):
        occupied = {s for s in self.on.values() if s is not None}
        return set(self.on) - occupied

    def on_table(self):
        return {b for b, s in self.on.items() if s is None}

    def show_facts(self):
        for block, support in sorted(self.on.items()):
            print(f"on_table({block})." if support is None else f"on({block}, {support}).")
        for block in sorted(self.clear_blocks()):
            print(f"clear({block}).")

if __name__ == "__main__":
    world = BlocksWorld({"A": "B", "B": None, "C": None})
    valid, errors = world.validate()
    print("Valid state:", valid)
    for error in errors:
        print("ERROR:", error)
    world.show_facts()
    print("Clear blocks:", sorted(world.clear_blocks()))
    print("Blocks on table:", sorted(world.on_table()))
