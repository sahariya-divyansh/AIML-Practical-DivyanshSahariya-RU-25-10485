# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 13 - Blocks World Problem

# A state is a dictionary that says what each block is resting on.
#   {"A": "B", "B": "table"}  means  on(A, B) and on_table(B)

BLOCKS = ["A", "B", "C"]


def on_table(state, x):
    return state[x] == "table"


def on(state, x, y):
    return state[x] == y


def clear(state, x):
    # a block is clear if no other block is on top of it
    return all(below != x for below in state.values())


def check_state(state):
    # returns a list of problems; an empty list means the state is valid
    errors = []
    for block in BLOCKS:
        if block not in state:
            errors.append(f"position of {block} is not given")
    for block, below in state.items():
        if block not in BLOCKS:
            errors.append(f"{block} is not a known block")
        if below == block:
            errors.append(f"{block} cannot be on itself")
        elif below != "table" and below not in BLOCKS:
            errors.append(f"{block} is on unknown object {below}")
    for block in BLOCKS:
        above = [b for b in state if on(state, b, block) and b != block]
        if len(above) > 1:
            errors.append(f"{' and '.join(above)} are both on {block}")
    # going down from any block must finally reach the table
    for block in state:
        seen = []
        current = block
        while current in state and current not in seen:
            seen.append(current)
            current = state[current]
        if current == block and len(seen) > 1:
            errors.append(f"{block} is part of a loop and never reaches the table")
    return errors


def facts(state):
    result = []
    for b in sorted(state):
        result.append(f"on_table({b})" if on_table(state, b) else f"on({b},{state[b]})")
    result += [f"clear({b})" for b in sorted(state) if clear(state, b)]
    return ", ".join(result)


def move(state, x, target):
    # move is legal only if x is clear and the target is the table or a clear block
    if not clear(state, x):
        return None, f"{x} is not clear"
    if target == x:
        return None, f"{x} cannot be put on itself"
    if state[x] == target:
        return None, f"{x} is already on {target}"
    if target != "table" and not clear(state, target):
        return None, f"{target} is not clear"
    new_state = dict(state)
    new_state[x] = target
    return new_state, "ok"


def main():
    tests = {
        "Tower A-B-C": {"A": "B", "B": "C", "C": "table"},
        "All on table": {"A": "table", "B": "table", "C": "table"},
        "Two on one block": {"A": "C", "B": "C", "C": "table"},
        "Loop": {"A": "B", "B": "A", "C": "table"},
        "On itself": {"A": "A", "B": "table", "C": "table"},
        "Missing block": {"A": "B", "B": "table"},
    }
    print("Checking stacking states")
    for name, state in tests.items():
        errors = check_state(state)
        print(f"\n{name}: {state}")
        if errors:
            print("  INVALID:", "; ".join(errors))
        else:
            print("  VALID:", facts(state))

    print("\nMoving blocks from the initial state to the tower A-B-C")
    state = {"C": "A", "A": "table", "B": "table"}
    goal = {"A": "B", "B": "C", "C": "table"}
    print("  Start:", facts(state))
    for block, target in [("A", "B"), ("C", "table"), ("B", "C"), ("A", "B")]:
        new_state, message = move(state, block, target)
        if new_state is None:
            print(f"  move({block}, {target}) -> not allowed, {message}")
        else:
            state = new_state
            print(f"  move({block}, {target}) -> {facts(state)}")
    print("  Goal reached:", state == goal)


if __name__ == "__main__":
    main()
