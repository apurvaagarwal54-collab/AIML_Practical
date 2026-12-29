"""Practical 29: Calculate TP, TN, FP, FN and classifier accuracy."""

def confusion_metrics(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Actual and predicted lists must have equal non-zero length.")
    tp = tn = fp = fn = 0
    for truth, guess in zip(actual, predicted):
        if truth == 1 and guess == 1:
            tp += 1
        elif truth == 0 and guess == 0:
            tn += 1
        elif truth == 0 and guess == 1:
            fp += 1
        else:
            fn += 1
    accuracy = (tp + tn) / len(actual)
    return tp, tn, fp, fn, accuracy

if __name__ == "__main__":
    actual =    [1, 0, 1, 1, 0, 1, 0, 0]
    predicted = [1, 0, 1, 0, 0, 1, 1, 0]
    tp, tn, fp, fn, accuracy = confusion_metrics(actual, predicted)
    print("Confusion Matrix")
    print("                 Predicted Positive  Predicted Negative")
    print(f"Actual Positive          {tp:>3}                 {fn:>3}")
    print(f"Actual Negative          {fp:>3}                 {tn:>3}")
    print(f"\nTP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"Accuracy = {accuracy * 100:.2f}%")
