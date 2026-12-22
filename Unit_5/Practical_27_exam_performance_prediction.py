# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 27 - Student Exam Performance Prediction

# Input : attendance (%) and internal marks (out of 30)
# Output: Pass or Fail
# A simple rule is compared with a logistic regression classifier.
# The data in data/student_exam.csv is made-up sample data.

from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA_FILE = Path(__file__).parent / "data" / "student_exam.csv"


def rule_based(attendance, internal):
    # IF attendance >= 75 AND internal >= 12 THEN Pass
    return "Pass" if attendance >= 75 and internal >= 12 else "Fail"


def main():
    df = pd.read_csv(DATA_FILE)
    print(f"Students: {len(df)}, {df['result'].value_counts().to_dict()}")
    print(df.head().to_string(index=False))
    print("\nAverage values by result:")
    print(df.groupby("result")[["attendance", "internal"]].mean().round(1).to_string())

    X, y = df[["attendance", "internal"]], df["result"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)

    rule_pred = [rule_based(a, i) for a, i in X_test.itertuples(index=False)]
    model_pred = model.predict(X_test)
    print(f"\nTested on {len(X_test)} students that were not used in training:")
    for name, pred in [("Rule based", rule_pred), ("Logistic regression", model_pred)]:
        table = confusion_matrix(y_test, pred, labels=["Pass", "Fail"])
        print(f"  {name:<20} accuracy = {accuracy_score(y_test, pred) * 100:.1f}%")
        print(f"     actual Pass: {table[0][0]} predicted Pass, {table[0][1]} predicted Fail")
        print(f"     actual Fail: {table[1][0]} predicted Pass, {table[1][1]} predicted Fail")

    print("\nPredictions for new students:")
    new = pd.DataFrame({"attendance": [92, 78, 60, 45], "internal": [26, 14, 21, 8]})
    pass_column = list(model.classes_).index("Pass")
    for (a, i), p in zip(new.itertuples(index=False), model.predict_proba(new)[:, pass_column]):
        print(f"  attendance {a}%, internal {i}/30 -> rule: {rule_based(a, i)}, "
              f"model: {'Pass' if p >= 0.5 else 'Fail'} (P(Pass) = {p:.2f})")


if __name__ == "__main__":
    main()
