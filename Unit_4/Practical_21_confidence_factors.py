# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 21 - Uncertain reasoning with Confidence Factors

# Certainty factor (CF) method used in the MYCIN expert system.
# CF is from -1 (surely false) to +1 (surely true); 0 means unknown.
#   IF A AND B  -> min of the CFs
#   IF A OR B   -> max of the CFs
#   conclusion  -> CF(rule) * CF(condition), used only when the condition is positive
#   two rules giving the same conclusion are combined with combine()

RULES = [
    ("R1", "AND", ["dark clouds", "high humidity"], "rain", 0.8),
    ("R2", "OR", ["falling pressure", "strong wind"], "rain", 0.6),
    ("R3", "AND", ["clear sky"], "rain", -0.7),
    ("R4", "AND", ["rain"], "carry umbrella", 0.9),
    ("R5", "AND", ["rain", "strong wind"], "cancel match", 0.7),
]


def combine(a, b):
    if a >= 0 and b >= 0:
        return a + b * (1 - a)
    if a < 0 and b < 0:
        return a + b * (1 + a)
    if min(abs(a), abs(b)) == 1:
        return 0.0          # one rule is sure it is true, the other is sure it is false
    return (a + b) / (1 - min(abs(a), abs(b)))


def meaning(cf):
    if cf >= 0.8:
        return "almost certain"
    if cf >= 0.5:
        return "probable"
    if cf >= 0.2:
        return "possible"
    if cf > -0.2:
        return "unknown"
    return "unlikely"


def infer(evidence):
    # rules are in order, so "rain" is complete before R4 and R5 use it
    cf = dict(evidence)
    for name, kind, conditions, conclusion, rule_cf in RULES:
        values = [cf.get(c, 0.0) for c in conditions]
        condition_cf = min(values) if kind == "AND" else max(values)
        if condition_cf <= 0:
            continue
        new = rule_cf * condition_cf
        old = cf.get(conclusion)
        cf[conclusion] = new if old is None else combine(old, new)
        text = f" {kind} ".join(conditions)
        line = f"  {name}: IF {text} THEN {conclusion}: {rule_cf} * {condition_cf:.2f} = {new:.3f}"
        if old is not None:
            line += f", combined with {old:.3f} -> {cf[conclusion]:.3f}"
        print(line)
    return cf


def main():
    cases = {
        "Case 1: stormy evening": {"dark clouds": 0.9, "high humidity": 0.7, "falling pressure": 0.8, "strong wind": 0.5},
        "Case 2: mixed signs": {"dark clouds": 0.4, "high humidity": 0.6, "clear sky": 0.5},
        "Case 3: sunny day": {"clear sky": 1.0, "strong wind": 0.2},
    }
    for title, evidence in cases.items():
        print(title)
        print("  Evidence:", ", ".join(f"{k} ({v})" for k, v in evidence.items()))
        cf = infer(evidence)
        for conclusion in ["rain", "carry umbrella", "cancel match"]:
            value = cf.get(conclusion, 0.0)
            print(f"  => {conclusion:<15} CF = {value:6.3f}  ({meaning(value)})")
        print()


if __name__ == "__main__":
    main()
