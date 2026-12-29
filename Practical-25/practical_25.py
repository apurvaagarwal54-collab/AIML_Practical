"""Practical 25: Naive Bayes classification for a small categorical dataset."""

from collections import Counter, defaultdict

DATA = [
    (("Sunny", "Hot", "High"), "No"),
    (("Sunny", "Hot", "Normal"), "No"),
    (("Overcast", "Hot", "High"), "Yes"),
    (("Rain", "Mild", "High"), "Yes"),
    (("Rain", "Cool", "Normal"), "Yes"),
    (("Rain", "Cool", "High"), "No"),
    (("Overcast", "Cool", "Normal"), "Yes"),
    (("Sunny", "Mild", "High"), "No"),
    (("Sunny", "Cool", "Normal"), "Yes"),
    (("Rain", "Mild", "Normal"), "Yes"),
]

def train(data):
    classes = Counter(label for _, label in data)
    feature_counts = defaultdict(Counter)
    feature_values = defaultdict(set)
    for features, label in data:
        for i, value in enumerate(features):
            feature_counts[(label, i)][value] += 1
            feature_values[i].add(value)
    return classes, feature_counts, feature_values

def predict(features, model):
    classes, feature_counts, feature_values = model
    total = sum(classes.values())
    scores = {}
    for label, class_count in classes.items():
        score = class_count / total
        for i, value in enumerate(features):
            # Laplace smoothing prevents zero probabilities.
            score *= (feature_counts[(label, i)][value] + 1) / (
                class_count + len(feature_values[i]))
        scores[label] = score
    return max(scores, key=scores.get), scores

if __name__ == "__main__":
    model = train(DATA)
    sample = ("Sunny", "Cool", "Normal")
    label, scores = predict(sample, model)
    print("Input features:", sample)
    print("Class scores:", scores)
    print("Predicted class:", label)
