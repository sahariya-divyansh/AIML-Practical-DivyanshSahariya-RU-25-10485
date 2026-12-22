# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 20 - Bayesian Network (Burglary-Alarm problem)

#   Burglary   Earthquake
#         \     /
#          Alarm
#         /     \
#   JohnCalls  MaryCalls
#
# Every node stores its parents and P(node = True | parents).
# Probability values are from Russell and Norvig, AI: A Modern Approach.

from itertools import product

NETWORK = {
    "Burglary": ([], {(): 0.001}),
    "Earthquake": ([], {(): 0.002}),
    "Alarm": (["Burglary", "Earthquake"],
              {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}),
    "JohnCalls": (["Alarm"], {(True,): 0.90, (False,): 0.05}),
    "MaryCalls": (["Alarm"], {(True,): 0.70, (False,): 0.01}),
}
NODES = list(NETWORK)


def probability(node, value, event):
    parents, table = NETWORK[node]
    p_true = table[tuple(event[p] for p in parents)]
    return p_true if value else 1 - p_true


def joint(event):
    # chain rule: product of P(node | parents) over all the nodes
    result = 1.0
    for node in NODES:
        result *= probability(node, event[node], event)
    return result


def all_events():
    for values in product([True, False], repeat=len(NODES)):
        yield dict(zip(NODES, values))


def query(node, evidence):
    # P(node = True | evidence) by adding up the matching joint probabilities
    total = {True: 0.0, False: 0.0}
    for event in all_events():
        if all(event[k] == v for k, v in evidence.items()):
            total[event[node]] += joint(event)
    return total[True] / (total[True] + total[False])


def main():
    print("Joint probability:")
    event = {"Burglary": False, "Earthquake": False, "Alarm": True, "JohnCalls": True, "MaryCalls": True}
    print("  P(John, Mary, Alarm, no Burglary, no Earthquake)")
    print("  = 0.90 * 0.70 * 0.001 * 0.999 * 0.998")
    print(f"  = {joint(event):.6f}")
    print(f"  Sum of all 32 joint probabilities = {sum(joint(e) for e in all_events()):.4f}")

    print("\nPosterior probabilities:")
    queries = [
        ("Alarm", {}),
        ("Burglary", {"JohnCalls": True}),
        ("Burglary", {"JohnCalls": True, "MaryCalls": True}),
        ("Earthquake", {"JohnCalls": True, "MaryCalls": True}),
        ("Burglary", {"Alarm": True}),
        ("Burglary", {"Alarm": True, "Earthquake": True}),
    ]
    for node, evidence in queries:
        given = ", ".join(f"{k}={v}" for k, v in evidence.items())
        label = f"P({node}{' | ' + given if given else ''})"
        print(f"  {label:<48} = {query(node, evidence):.4f}")
    print("\nThe last two lines show 'explaining away': once an earthquake is known,")
    print("it explains the alarm, so a burglary becomes much less likely.")


if __name__ == "__main__":
    main()
