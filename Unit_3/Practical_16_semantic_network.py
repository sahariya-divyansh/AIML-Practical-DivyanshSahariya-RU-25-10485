# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 16 - Semantic Network and Forward Chaining

# The network is a dictionary: node -> list of (relation, node)
NETWORK = {
    "Tweety": [("is_a", "Canary")],
    "Pingu": [("is_a", "Penguin")],
    "Canary": [("is_a", "Bird"), ("has_colour", "Yellow")],
    "Penguin": [("is_a", "Bird"), ("cannot", "Fly")],
    "Bird": [("is_a", "Animal"), ("has_part", "Wings"), ("can", "Fly")],
    "Animal": [("can", "Breathe"), ("needs", "Food")],
    "Wings": [("made_of", "Feathers")],
}


def get_facts(network):
    return {(node, relation, other) for node, links in network.items() for relation, other in links}


# Each rule looks at the known facts and returns (new fact, reason) pairs.
def rule_transitive(facts):
    # IF X is_a Y AND Y is_a Z THEN X is_a Z
    for x, r1, y in facts:
        for y2, r2, z in facts:
            if r1 == r2 == "is_a" and y == y2:
                yield (x, "is_a", z), f"{x} is_a {y}, {y} is_a {z}"


def rule_exception(facts):
    # IF X is_a Y AND Y cannot Z THEN X cannot Z
    for x, r1, y in facts:
        for y2, r2, z in facts:
            if r1 == "is_a" and r2 == "cannot" and y == y2:
                yield (x, "cannot", z), f"{x} is_a {y}, {y} cannot {z}"


def rule_inherit(facts):
    # IF X is_a Y AND Y has a property THEN X has it too,
    # unless X is known to be an exception (penguins cannot fly)
    for x, r1, y in facts:
        if r1 != "is_a":
            continue
        for y2, r2, z in facts:
            if y == y2 and r2 not in ("is_a", "cannot"):
                if r2 == "can" and (x, "cannot", z) in facts:
                    continue
                yield (x, r2, z), f"{x} is_a {y}, {y} {r2} {z}"


def rule_part_material(facts):
    # IF X has_part Y AND Y made_of Z THEN X has Z
    for x, r1, y in facts:
        for y2, r2, z in facts:
            if r1 == "has_part" and r2 == "made_of" and y == y2:
                yield (x, "has", z), f"{x} has_part {y}, {y} made_of {z}"


def forward_chain(facts, rules):
    # apply the rules again and again until no new fact is found
    facts = set(facts)
    history = []
    while True:
        new = {}
        for rule in rules:
            for fact, reason in rule(sorted(facts)):
                if fact not in facts and fact not in new:
                    new[fact] = reason
        if not new:
            return facts, history
        facts |= set(new)
        history.append(new)


def main():
    start = get_facts(NETWORK)
    print("Semantic network:")
    for node, links in NETWORK.items():
        for relation, other in links:
            print(f"  {node} --{relation}--> {other}")

    # Forward chaining never removes a fact, so all the exceptions must be found
    # in stage 1, before any ability is inherited in stage 2.
    stages = [("Stage 1: is_a links and exceptions", [rule_transitive, rule_exception]),
              ("Stage 2: inherited properties", [rule_inherit, rule_part_material])]
    facts = start
    for title, rules in stages:
        print(f"\nForward chaining, {title}")
        facts, history = forward_chain(facts, rules)
        for i, new in enumerate(history, start=1):
            print(f"  Pass {i}: {len(new)} new facts")
            for fact, reason in sorted(new.items()):
                print(f"    {' '.join(fact):<26} because {reason}")
    print(f"  Known facts increased from {len(start)} to {len(facts)}")

    print("\nQueries:")
    for query in [("Tweety", "is_a", "Animal"), ("Tweety", "can", "Fly"), ("Pingu", "can", "Fly"),
                  ("Pingu", "can", "Breathe"), ("Tweety", "has", "Feathers")]:
        print(f"  {' '.join(query)}? {'Yes' if query in facts else 'No'}")


if __name__ == "__main__":
    main()
