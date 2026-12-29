"""Practical 26: Normalize numerical data using Min-Max and Z-score scaling."""

def min_max_scale(values):
    low, high = min(values), max(values)
    if high == low:
        return [0.0 for _ in values]
    return [(x - low) / (high - low) for x in values]

def standardize(values):
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    std = variance ** 0.5
    if std == 0:
        return [0.0 for _ in values]
    return [(x - mean) / std for x in values]

if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print("Original:", data)
    print("Min-Max scaled:", [round(x, 3) for x in min_max_scale(data)])
    print("Standardized:", [round(x, 3) for x in standardize(data)])
    print("\nOptional pandas/scikit-learn equivalent:")
    try:
        import pandas as pd
        from sklearn.preprocessing import MinMaxScaler, StandardScaler
        frame = pd.DataFrame({"marks": data})
        print("Min-Max:\n", MinMaxScaler().fit_transform(frame))
        print("Standard:\n", StandardScaler().fit_transform(frame))
    except ImportError:
        print("Install optional libraries with: pip install pandas scikit-learn")
