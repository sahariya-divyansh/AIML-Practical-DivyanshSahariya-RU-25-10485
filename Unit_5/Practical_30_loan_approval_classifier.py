# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 30 - Loan Approval classifier with Precision, Recall and F1

# Two classifiers are written by hand and compared:
#   1. K-Nearest Neighbours (distance based)
#   2. A fixed set of IF-THEN rules (rule based)
# The data in data/loan_applications.csv is made-up sample data.

import csv
import math
import random
from collections import Counter
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "loan_applications.csv"
K = 5


def load_data():
    with open(DATA_FILE, newline="") as f:
        return [((float(r["monthly_income_k"]), float(r["credit_score"]), float(r["loan_amount_k"])), r["status"])
                for r in csv.DictReader(f)]


class KNN:
    def __init__(self, k):
        self.k = k

    def fit(self, rows):
        # Min-Max scaling, learnt from the training data only. Without it the
        # loan amount would dominate the distance because its values are large.
        columns = list(zip(*(x for x, _ in rows)))
        self.low = [min(c) for c in columns]
        self.high = [max(c) for c in columns]
        self.rows = [(self.scale(x), label) for x, label in rows]
        return self

    def scale(self, x):
        return [(v - lo) / (hi - lo) for v, lo, hi in zip(x, self.low, self.high)]

    def predict(self, x):
        point = self.scale(x)
        nearest = sorted(self.rows, key=lambda row: math.dist(point, row[0]))[:self.k]
        return Counter(label for _, label in nearest).most_common(1)[0][0]


def rule_based(x):
    income, credit, loan = x
    if credit < 600:
        return "Rejected"
    if credit >= 750 and loan <= 12 * income:
        return "Approved"
    if income >= 40 and loan <= 10 * income:
        return "Approved"
    return "Rejected"


def evaluate(name, actual, predicted):
    pairs = Counter(zip(actual, predicted))
    tp, fn = pairs[("Approved", "Approved")], pairs[("Approved", "Rejected")]
    fp, tn = pairs[("Rejected", "Approved")], pairs[("Rejected", "Rejected")]
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"\n{name}")
    print(f"  TP = {tp}, FN = {fn}, FP = {fp}, TN = {tn}")
    print(f"  Accuracy  = {(tp + tn) / len(actual):.3f}")
    print(f"  Precision = {tp}/{tp + fp} = {precision:.3f}  (approved loans that were correct)")
    print(f"  Recall    = {tp}/{tp + fn} = {recall:.3f}  (good applicants that were approved)")
    print(f"  F1-score  = {f1:.3f}")
    return precision, recall, f1


def main():
    rows = load_data()
    random.Random(42).shuffle(rows)
    split = int(0.7 * len(rows))
    train, test = rows[:split], rows[split:]
    print(f"Applications: {len(rows)} ({len(train)} for training, {len(test)} for testing)")
    print("Positive class: Approved")

    knn = KNN(K).fit(train)
    actual = [label for _, label in test]
    evaluate(f"KNN classifier (k = {K})", actual, [knn.predict(x) for x, _ in test])
    evaluate("Rule based classifier", actual, [rule_based(x) for x, _ in test])

    print("\nNew applications (income and loan in thousand rupees):")
    for x in [(80, 760, 300), (25, 520, 600), (50, 680, 450)]:
        print(f"  income {x[0]}, credit score {x[1]}, loan {x[2]} -> KNN: {knn.predict(x)}, rules: {rule_based(x)}")


if __name__ == "__main__":
    main()
