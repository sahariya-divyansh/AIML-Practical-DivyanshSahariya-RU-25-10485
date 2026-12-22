# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 28 - Bias-Variance tradeoff

# The complexity of a decision tree is changed through its maximum depth.
#   small depth -> too simple  -> high bias     (underfitting)
#   large depth -> too complex -> high variance (overfitting)
#
# For each depth, 100 trees are trained on 100 different training sets.
#   main prediction = what most of the trees say for a test point
#   bias            = how often the main prediction differs from the best possible answer
#   variance        = how often a single tree differs from the main prediction

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_moons
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

DEPTHS = [1, 2, 3, 4, 5, 6, 8, 10, 15]
ROUNDS = 100
NOISE = 0.35
CHART = Path(__file__).parent / "bias_variance_tradeoff.png"


def measure(depth, X_test, y_test, y_ideal):
    train_error = []
    predictions = []
    for r in range(ROUNDS):
        X, y = make_moons(n_samples=150, noise=NOISE, random_state=r)
        tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X, y)
        train_error.append(np.mean(tree.predict(X) != y))
        predictions.append(tree.predict(X_test))
    predictions = np.array(predictions)
    main_prediction = (predictions.mean(axis=0) >= 0.5).astype(int)
    return (np.mean(train_error), np.mean(predictions != y_test),
            np.mean(main_prediction != y_ideal), np.mean(predictions != main_prediction))


def main():
    X_test, y_test = make_moons(n_samples=2000, noise=NOISE, random_state=9999)
    # The test labels are noisy, so the best possible answer is estimated
    # by a vote of 201 neighbours among 100000 points.
    X_big, y_big = make_moons(n_samples=100000, noise=NOISE, random_state=8888)
    y_ideal = KNeighborsClassifier(201).fit(X_big, y_big).predict(X_test)
    noise = np.mean(y_ideal != y_test)

    print("Depth  Train error  Test error   Bias  Variance")
    rows = []
    for depth in DEPTHS:
        row = measure(depth, X_test, y_test, y_ideal)
        rows.append(row)
        print(f"{depth:>5}  {row[0]:>11.3f}  {row[1]:>10.3f}  {row[2]:>5.3f}  {row[3]:>8.3f}")
    rows = np.array(rows)
    best = int(np.argmin(rows[:, 1]))
    print(f"\nError that no classifier can remove (noise) = {noise:.3f}")
    print(f"Lowest test error is at depth {DEPTHS[best]}")
    print(f"  Depth {DEPTHS[0]}: bias is highest, the model underfits")
    print(f"  Depth {DEPTHS[-1]}: train error is {rows[-1, 0]:.3f} but test error is {rows[-1, 1]:.3f}, the model overfits")

    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.2))
    left.plot(DEPTHS, rows[:, 0], "o-", color="tab:blue", label="Train error")
    left.plot(DEPTHS, rows[:, 1], "s-", color="tab:orange", label="Test error")
    left.axvline(DEPTHS[best], color="grey", linestyle="--", label=f"Best depth = {DEPTHS[best]}")
    left.set_title("Train and test error")
    right.plot(DEPTHS, rows[:, 2], "o-", color="tab:blue", label="Bias")
    right.plot(DEPTHS, rows[:, 3], "s-", color="tab:orange", label="Variance")
    right.set_title("Bias and variance")
    for ax in (left, right):
        ax.set_xlabel("Maximum depth of the tree (complexity)")
        ax.set_ylabel("Error rate")
        ax.set_ylim(bottom=0)
        ax.grid(alpha=0.3)
        ax.legend()
    fig.tight_layout()
    fig.savefig(CHART, dpi=120)
    print("Chart saved as", CHART.name)


if __name__ == "__main__":
    main()
