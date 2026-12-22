# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 4 - Reasoning Under Uncertainty and Game Playing
# Practical : 22 - Weather prediction with Bayesian reasoning

# P(weather | humidity, temperature) is proportional to
#   P(weather) * P(humidity | weather) * P(temperature | weather)
# The probabilities are learnt by counting past observations (sample data).

from collections import Counter

LEVELS = {"humidity": ["low", "medium", "high"], "temperature": ["cool", "mild", "hot"]}

# (humidity %, temperature in Celsius, weather)
HISTORY = [
    (85, 22, "Rainy"), (90, 24, "Rainy"), (88, 20, "Rainy"), (78, 26, "Rainy"), (92, 19, "Rainy"), (74, 31, "Rainy"),
    (65, 24, "Cloudy"), (70, 22, "Cloudy"), (60, 27, "Cloudy"), (75, 21, "Cloudy"), (55, 19, "Cloudy"), (68, 28, "Cloudy"),
    (30, 34, "Sunny"), (35, 36, "Sunny"), (40, 33, "Sunny"), (25, 38, "Sunny"), (45, 29, "Sunny"), (38, 31, "Sunny"),
    (50, 32, "Sunny"), (35, 25, "Sunny"),
]


def humidity_level(h):
    return "low" if h < 50 else "medium" if h < 72 else "high"


def temperature_level(t):
    return "cool" if t < 23 else "mild" if t < 30 else "hot"


def train(history):
    classes = Counter(w for _, _, w in history)
    counts = Counter()
    for h, t, w in history:
        counts[("humidity", humidity_level(h), w)] += 1
        counts[("temperature", temperature_level(t), w)] += 1
    return classes, counts


def likelihood(model, feature, level, weather):
    # Laplace smoothing (+1) so that an unseen value does not make everything zero
    classes, counts = model
    return (counts[(feature, level, weather)] + 1) / (classes[weather] + len(LEVELS[feature]))


def predict(model, h, t):
    classes, _ = model
    total = sum(classes.values())
    scores = {}
    for w in classes:
        scores[w] = (classes[w] / total
                     * likelihood(model, "humidity", humidity_level(h), w)
                     * likelihood(model, "temperature", temperature_level(t), w))
    s = sum(scores.values())
    return {w: score / s for w, score in scores.items()}


def main():
    model = train(HISTORY)
    classes, _ = model
    print("Prior probabilities:")
    for w, c in classes.items():
        print(f"  P({w}) = {c}/{len(HISTORY)} = {c / len(HISTORY):.2f}")

    for feature, levels in LEVELS.items():
        print(f"\nP({feature} | weather):")
        print("  " + " " * 8 + "".join(f"{level:>8}" for level in levels))
        for w in classes:
            print(f"  {w:<8}" + "".join(f"{likelihood(model, feature, level, w):8.2f}" for level in levels))

    print("\nPredictions:")
    for h, t in [(87, 21), (32, 35), (64, 26), (75, 33)]:
        result = predict(model, h, t)
        best = max(result, key=result.get)
        text = ", ".join(f"{w} {p:.2f}" for w, p in result.items())
        print(f"  Humidity {h}% ({humidity_level(h)}), temperature {t} C ({temperature_level(t)})")
        print(f"    {text}  ->  {best}")

    correct = sum(max(r := predict(model, h, t), key=r.get) == w for h, t, w in HISTORY)
    print(f"\nCorrect on the training data itself: {correct}/{len(HISTORY)}")


if __name__ == "__main__":
    main()
