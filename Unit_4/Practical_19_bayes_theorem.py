# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 19 - Bayes' Theorem for a diagnostic scenario

# D = person has the disease, + = test is positive (made-up numbers)
#   P(D|+) = P(+|D) * P(D) / P(+)
#   P(+)   = P(+|D) * P(D) + P(+|not D) * P(not D)


def posterior(prior, p_e_given_h, p_e_given_not_h):
    evidence = p_e_given_h * prior + p_e_given_not_h * (1 - prior)
    return p_e_given_h * prior / evidence, evidence


def main():
    prior = 0.01            # 1% of people have the disease
    sensitivity = 0.95      # P(+|D)
    false_positive = 0.05   # P(+|not D)

    print("Given:")
    print(f"  Prior P(D)              = {prior}")
    print(f"  Sensitivity P(+|D)      = {sensitivity}")
    print(f"  False positive P(+|~D)  = {false_positive}")

    p_pos, evidence = posterior(prior, sensitivity, false_positive)
    print("\nTest is positive:")
    print(f"  P(+)   = {sensitivity}*{prior} + {false_positive}*{1 - prior} = {evidence:.4f}")
    print(f"  P(D|+) = {sensitivity}*{prior} / {evidence:.4f} = {p_pos:.4f}")

    p_neg, evidence_neg = posterior(prior, 1 - sensitivity, 1 - false_positive)
    print("\nTest is negative:")
    print(f"  P(-)   = {evidence_neg:.4f}")
    print(f"  P(D|-) = {p_neg:.6f}")

    # the old posterior becomes the new prior (tests assumed independent)
    second, _ = posterior(p_pos, sensitivity, false_positive)
    print("\nA second independent test is also positive:")
    print(f"  P(D|+,+) = {second:.4f}")

    print("\nEffect of the prior on P(D|+):")
    for p in [0.001, 0.01, 0.1, 0.3, 0.5]:
        print(f"  P(D) = {p:<6} ->  P(D|+) = {posterior(p, sensitivity, false_positive)[0]:.4f}")

    print("\nCheck by counting 100000 people:")
    sick = 100000 * prior
    true_pos = sick * sensitivity
    false_pos = (100000 - sick) * false_positive
    print(f"  {true_pos:.0f} true positives and {false_pos:.0f} false positives")
    print(f"  {true_pos:.0f} / {true_pos + false_pos:.0f} = {true_pos / (true_pos + false_pos):.4f}")


if __name__ == "__main__":
    main()
