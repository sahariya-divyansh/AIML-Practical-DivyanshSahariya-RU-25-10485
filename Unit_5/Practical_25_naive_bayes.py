# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 25 - Naive Bayes classifier

# The classifier is written by hand first and then compared with scikit-learn.

from collections import Counter

import numpy as np
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder

FEATURES = ["Outlook", "Temperature", "Humidity", "Wind"]

# The well-known "Play Tennis" dataset (Tom Mitchell, Machine Learning)
DATA = [
    ("Sunny", "Hot", "High", "Weak", "No"), ("Sunny", "Hot", "High", "Strong", "No"),
    ("Overcast", "Hot", "High", "Weak", "Yes"), ("Rain", "Mild", "High", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Weak", "Yes"), ("Rain", "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"), ("Sunny", "Mild", "High", "Weak", "No"),
    ("Sunny", "Cool", "Normal", "Weak", "Yes"), ("Rain", "Mild", "Normal", "Weak", "Yes"),
    ("Sunny", "Mild", "Normal", "Strong", "Yes"), ("Overcast", "Mild", "High", "Strong", "Yes"),
    ("Overcast", "Hot", "Normal", "Weak", "Yes"), ("Rain", "Mild", "High", "Strong", "No"),
]


class NaiveBayes:
    def __init__(self, smoothing=1):
        self.smoothing = smoothing      # 1 = Laplace smoothing, 0 = plain counting

    def fit(self, X, y):
        self.class_count = Counter(y)
        self.values = [sorted(set(column)) for column in zip(*X)]
        self.count = Counter()
        for row, label in zip(X, y):
            for i, value in enumerate(row):
                self.count[(i, value, label)] += 1
        return self

    def likelihood(self, i, value, label):
        top = self.count[(i, value, label)] + self.smoothing
        return top / (self.class_count[label] + self.smoothing * len(self.values[i]))

    def predict_proba(self, row, show=False):
        total = sum(self.class_count.values())
        scores = {}
        for label in sorted(self.class_count):
            score = self.class_count[label] / total
            terms = [f"{score:.3f}"]
            for i, value in enumerate(row):
                p = self.likelihood(i, value, label)
                terms.append(f"{p:.3f}")
                score *= p
            scores[label] = score
            if show:
                print(f"  {label:<3}: {' * '.join(terms)} = {score:.5f}")
        s = sum(scores.values())
        return {label: score / s for label, score in scores.items()}

    def predict(self, row):
        probs = self.predict_proba(row)
        return max(probs, key=probs.get)


def main():
    X = [row[:4] for row in DATA]
    y = [row[4] for row in DATA]
    test = ("Sunny", "Cool", "High", "Strong")
    print(f"Dataset: {len(DATA)} days, Play = {dict(Counter(y))}")
    print("New day:", dict(zip(FEATURES, test)))

    for smoothing, title in [(0, "Without smoothing"), (1, "With Laplace smoothing")]:
        print(f"\n{title}: P(class) * P(each feature value | class)")
        probs = NaiveBayes(smoothing).fit(X, y).predict_proba(test, show=True)
        print(f"  P(No) = {probs['No']:.4f}, P(Yes) = {probs['Yes']:.4f}  ->  Play = {max(probs, key=probs.get)}")

    model = NaiveBayes(1).fit(X, y)
    encoder = OrdinalEncoder()
    X_num = encoder.fit_transform(X)
    sk = CategoricalNB(alpha=1).fit(X_num, y)
    p_no, p_yes = sk.predict_proba(encoder.transform([test]))[0]
    print(f"\nscikit-learn CategoricalNB: P(No) = {p_no:.4f}, P(Yes) = {p_yes:.4f}")

    ours = np.array([model.predict(row) for row in X])
    print("Same predictions as scikit-learn on all 14 days:", bool((ours == sk.predict(X_num)).all()))
    print(f"Training accuracy: {(ours == np.array(y)).mean() * 100:.2f}%")


if __name__ == "__main__":
    main()
