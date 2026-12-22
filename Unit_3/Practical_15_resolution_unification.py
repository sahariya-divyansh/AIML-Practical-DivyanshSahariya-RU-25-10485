# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 15 - Resolution Principle and Unification in First Order Logic

# How logic is written in this program:
#   variable  : a string starting with a small letter,   e.g. "x"
#   constant  : a string starting with a capital letter, e.g. "West"
#   predicate : a tuple, e.g. ("Sells", "x", "y", "z")
#   literal   : (True, predicate) or (False, predicate) for NOT predicate
#   clause    : a frozenset of literals joined by OR


# ---------- UNIFICATION ----------
def is_variable(t):
    return isinstance(t, str) and t[0].islower()


def substitute(t, subst):
    if is_variable(t):
        return substitute(subst[t], subst) if t in subst else t
    if isinstance(t, tuple):
        return (t[0],) + tuple(substitute(a, subst) for a in t[1:])
    return t


def occurs(var, t):
    # x cannot be unified with something that contains x, e.g. F(x)
    if var == t:
        return True
    return isinstance(t, tuple) and any(occurs(var, a) for a in t[1:])


def unify(a, b, subst=None):
    # returns the most general unifier as a dictionary, or None if it fails
    subst = {} if subst is None else subst
    a, b = substitute(a, subst), substitute(b, subst)
    if a == b:
        return subst
    if is_variable(a):
        return None if occurs(a, b) else {**subst, a: b}
    if is_variable(b):
        return unify(b, a, subst)
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and len(a) == len(b):
        for x, y in zip(a[1:], b[1:]):
            subst = unify(x, y, subst)
            if subst is None:
                return None
        return subst
    return None


# ---------- PRINTING ----------
def term_text(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(term_text(a) for a in t[1:])})"
    return t


def clause_text(clause):
    if not clause:
        return "EMPTY CLAUSE"
    return " v ".join(sorted(("" if sign else "~") + term_text(p) for sign, p in clause))


# ---------- RESOLUTION ----------
def rename(clause, suffix):
    # gives both clauses different variable names before they are resolved
    def new(t):
        if is_variable(t):
            return t + suffix
        if isinstance(t, tuple):
            return (t[0],) + tuple(new(a) for a in t[1:])
        return t
    return frozenset((sign, new(p)) for sign, p in clause)


def tidy(clause):
    # renames variables to x1, x2, ... so that equal clauses look equal
    names = {}

    def new(t):
        if is_variable(t):
            return names.setdefault(t, f"x{len(names) + 1}")
        if isinstance(t, tuple):
            return (t[0],) + tuple(new(a) for a in t[1:])
        return t
    return frozenset((sign, new(p)) for sign, p in sorted(clause, key=str))


def resolve(c1, c2):
    c1, c2 = rename(c1, "_a"), rename(c2, "_b")
    for sign1, p1 in sorted(c1, key=str):
        for sign2, p2 in sorted(c2, key=str):
            if sign1 == sign2:
                continue
            mgu = unify(p1, p2)
            if mgu is not None:
                rest = (c1 - {(sign1, p1)}) | (c2 - {(sign2, p2)})
                yield tidy(frozenset((s, substitute(p, mgu)) for s, p in rest))


def prove(kb, goal, limit=500):
    """Proves goal by refutation: add NOT goal and derive the empty clause.
    Set-of-support strategy: every step uses NOT goal or something derived from it."""
    clauses = [tidy(c) for c in kb]
    negated = tidy(frozenset({(not goal[0], goal[1])}))
    parents = {c: None for c in clauses}
    parents[negated] = None
    waiting = [negated]
    used = list(clauses)
    while waiting and len(parents) <= limit:
        waiting.sort(key=len)                # shortest clause first
        current = waiting.pop(0)
        used.append(current)
        for other in list(used):
            for new in resolve(current, other):
                if new in parents:
                    continue
                parents[new] = (current, other)
                if not new:
                    return proof_steps(new, parents)
                waiting.append(new)
    return None


def proof_steps(clause, parents):
    steps = []

    def visit(c):
        if parents[c] is None or any(c == s[2] for s in steps):
            return
        a, b = parents[c]
        visit(a)
        visit(b)
        steps.append((a, b, c))
    visit(clause)
    return steps


def main():
    print("PART 1: UNIFICATION")
    examples = [
        (("Knows", "John", "x"), ("Knows", "y", "Mary")),
        (("Knows", "John", "x"), ("Knows", "y", ("Mother", "y"))),
        (("Loves", "x", "x"), ("Loves", "John", "Mary")),
        (("P", "x"), ("P", ("F", "x"))),
    ]
    for a, b in examples:
        mgu = unify(a, b)
        if mgu is None:
            answer = "cannot be unified"
        else:
            answer = "{" + ", ".join(f"{v}/{term_text(substitute(v, mgu))}" for v in mgu) + "}"
        print(f"  {term_text(a)}  and  {term_text(b)}  ->  {answer}")

    print("\nPART 2: RESOLUTION")
    print("It is a crime for an American to sell weapons to hostile nations. Nono, an enemy")
    print("of America, has missiles, and all of its missiles were sold to it by West, an American.")
    T, F = True, False
    kb = [
        frozenset({(F, ("American", "x")), (F, ("Weapon", "y")), (F, ("Sells", "x", "y", "z")),
                   (F, ("Hostile", "z")), (T, ("Criminal", "x"))}),
        frozenset({(F, ("Missile", "x")), (F, ("Owns", "Nono", "x")), (T, ("Sells", "West", "x", "Nono"))}),
        frozenset({(F, ("Enemy", "x", "America")), (T, ("Hostile", "x"))}),
        frozenset({(F, ("Missile", "x")), (T, ("Weapon", "x"))}),
        frozenset({(T, ("Owns", "Nono", "M1"))}),
        frozenset({(T, ("Missile", "M1"))}),
        frozenset({(T, ("American", "West"))}),
        frozenset({(T, ("Enemy", "Nono", "America"))}),
    ]
    print("\nKnowledge base in clause form:")
    for i, clause in enumerate(kb, start=1):
        print(f"  {i}. {clause_text(tidy(clause))}")

    for goal in [(T, ("Criminal", "West")), (T, ("Criminal", "Nono"))]:
        print(f"\nTo prove: {term_text(goal[1])}")
        print(f"Assume the opposite: ~{term_text(goal[1])}")
        steps = prove(kb, goal)
        if steps is None:
            print("  Empty clause was not derived, so the goal cannot be proved from this knowledge base.")
            continue
        for i, (a, b, c) in enumerate(steps, start=1):
            print(f"  Step {i}: {clause_text(a)}")
            print(f"     with: {clause_text(b)}")
            print(f"    gives: {clause_text(c)}")
        print("  Contradiction found, so the goal is PROVED.")


if __name__ == "__main__":
    main()
