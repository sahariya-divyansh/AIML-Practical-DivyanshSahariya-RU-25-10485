# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 29 - Accuracy from a Confusion Matrix

# Spam filter example: 1 = spam (positive class), 0 = not spam (negative class)
#   Accuracy = (TP + TN) / (TP + TN + FP + FN)

from sklearn.metrics import accuracy_score, confusion_matrix


def count_outcomes(actual, predicted):
    tp = tn = fp = fn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1:
            tp += 1
        elif a == 0 and p == 0:
            tn += 1
        elif a == 0 and p == 1:
            fp += 1
        else:
            fn += 1
    return tp, tn, fp, fn


def accuracy(tp, tn, fp, fn):
    return (tp + tn) / (tp + tn + fp + fn)


def main():
    actual = [1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1]
    predicted = [1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1]
    print("Actual   :", actual)
    print("Predicted:", predicted)

    tp, tn, fp, fn = count_outcomes(actual, predicted)
    print("\nConfusion matrix:")
    print("                  Predicted Spam   Predicted Not Spam")
    print(f"  Actual Spam     TP = {tp:<13} FN = {fn}")
    print(f"  Actual Not Spam FP = {fp:<13} TN = {tn}")

    acc = accuracy(tp, tn, fp, fn)
    print(f"\nAccuracy = ({tp} + {tn}) / ({tp} + {tn} + {fp} + {fn}) = {tp + tn}/{len(actual)} = {acc * 100:.2f}%")
    print(f"Error rate = {(1 - acc) * 100:.2f}%")

    sk_tn, sk_fp, sk_fn, sk_tp = confusion_matrix(actual, predicted).ravel()
    same = (tp, tn, fp, fn) == (sk_tp, sk_tn, sk_fp, sk_fn) and acc == accuracy_score(actual, predicted)
    print("Same result as scikit-learn:", bool(same))

    # accuracy can mislead when one class is rare
    print("\n100 mails with only 5 spam, and a filter that always says 'not spam':")
    tp, tn, fp, fn = count_outcomes([1] * 5 + [0] * 95, [0] * 100)
    print(f"  TP = {tp}, TN = {tn}, FP = {fp}, FN = {fn}, accuracy = {accuracy(tp, tn, fp, fn) * 100:.2f}%")
    print("  Accuracy looks high although no spam was caught, so recall must also be checked.")


if __name__ == "__main__":
    main()
