# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 18 - Expert System for Car Fault Diagnosis

# Knowledge base of production rules: IF all conditions are true THEN conclusion
# Run with --ask to answer the questions yourself.

import sys

RULES = [
    ("R1", {"engine does not crank", "headlights are dim"}, "battery is weak"),
    ("R2", {"battery is weak", "battery terminals are corroded"}, "FAULT: dirty battery terminals"),
    ("R3", {"battery is weak", "battery is old"}, "FAULT: dead battery"),
    ("R4", {"engine does not crank", "headlights are bright"}, "FAULT: faulty starter motor"),
    ("R5", {"engine cranks", "engine does not start"}, "fuel or spark problem"),
    ("R6", {"fuel or spark problem", "fuel gauge shows empty"}, "FAULT: no fuel"),
    ("R7", {"fuel or spark problem", "spark plugs are black"}, "FAULT: bad spark plugs"),
    ("R8", {"temperature gauge is high", "coolant level is low"}, "FAULT: coolant leak"),
    ("R9", {"brakes make a squealing noise"}, "FAULT: worn brake pads"),
]

ADVICE = {
    "FAULT: dirty battery terminals": "Get the terminals cleaned and tightened.",
    "FAULT: dead battery": "Recharge or replace the battery.",
    "FAULT: faulty starter motor": "Get the starter motor repaired.",
    "FAULT: no fuel": "Refill the fuel tank.",
    "FAULT: bad spark plugs": "Replace the spark plugs.",
    "FAULT: coolant leak": "Stop driving. Let the engine cool fully before anyone opens the cap.",
    "FAULT: worn brake pads": "Do not drive until the brake pads are replaced.",
}


def diagnose(symptoms):
    # forward chaining: fire rules until nothing new can be concluded
    facts = set(symptoms)
    fired = []
    changed = True
    while changed:
        changed = False
        for name, conditions, conclusion in RULES:
            if conditions <= facts and conclusion not in facts:
                facts.add(conclusion)
                fired.append((name, conditions, conclusion))
                changed = True
    return [c for _, _, c in fired if c.startswith("FAULT")], fired


def show(symptoms):
    print("Symptoms:", ", ".join(symptoms) or "none")
    faults, fired = diagnose(symptoms)
    for name, conditions, conclusion in fired:
        print(f"  {name}: IF {' AND '.join(sorted(conditions))} THEN {conclusion}")
    if not faults:
        print("  No fault identified, please visit a mechanic.")
    for fault in faults:
        print(f"  => {fault}. Advice: {ADVICE[fault]}")
    print()


def ask_user():
    conclusions = {c for _, _, c in RULES}
    questions = []
    for _, conditions, _ in RULES:
        for c in sorted(conditions):
            if c not in conclusions and c not in questions:
                questions.append(c)
    print("Answer y or n:")
    show([q for q in questions if input(f"  {q}? ").strip().lower().startswith("y")])


def main():
    print("CAR FAULT DIAGNOSIS EXPERT SYSTEM\n")
    if "--ask" in sys.argv:
        ask_user()
        return
    show(["engine does not crank", "headlights are dim", "battery is old"])
    show(["engine cranks", "engine does not start", "fuel gauge shows empty"])
    show(["temperature gauge is high", "coolant level is low", "brakes make a squealing noise"])
    show(["engine does not crank"])


if __name__ == "__main__":
    main()
