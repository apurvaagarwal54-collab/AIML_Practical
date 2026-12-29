"""Practical 30: Rule-based loan approval and precision, recall, F1 evaluation."""

def approve_loan(income, credit_score, existing_debt):
    # Illustrative rules only; not suitable for real lending decisions.
    return int(income >= 30000 and credit_score >= 650 and existing_debt <= 20000)

def evaluate(actual, predicted):
    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / len(actual) if actual else 0.0
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn,
            "accuracy": accuracy, "precision": precision,
            "recall": recall, "f1_score": f1}

if __name__ == "__main__":
    applicants = [
        (45000, 720, 10000), (25000, 610, 5000), (52000, 690, 12000),
        (28000, 700, 10000), (60000, 780, 5000), (35000, 630, 25000),
    ]
    actual_approval = [1, 0, 1, 0, 1, 0]
    predictions = [approve_loan(*person) for person in applicants]
    print("Predictions:", predictions)
    print("Evaluation:")
    for metric, value in evaluate(actual_approval, predictions).items():
        print(f"{metric}: {value:.3f}" if isinstance(value, float) else f"{metric}: {value}")
