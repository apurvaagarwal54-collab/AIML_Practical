"""Practical 22: Estimate weather class from humidity and temperature observations."""

# Illustrative Gaussian Naive Bayes parameters: (prior, humidity mean/std, temp mean/std)
MODEL = {
    "Rainy": (0.35, 85, 8, 22, 3),
    "Sunny": (0.40, 45, 12, 30, 4),
    "Cloudy": (0.25, 65, 10, 25, 3),
}

import math

def gaussian_pdf(x, mean, std):
    return math.exp(-0.5 * ((x - mean) / std) ** 2) / (std * math.sqrt(2 * math.pi))

def predict_weather(humidity, temperature):
    scores = {}
    for weather, (prior, h_mean, h_std, t_mean, t_std) in MODEL.items():
        scores[weather] = (prior * gaussian_pdf(humidity, h_mean, h_std)
                           * gaussian_pdf(temperature, t_mean, t_std))
    total = sum(scores.values())
    probabilities = {k: v / total for k, v in scores.items()}
    return max(probabilities, key=probabilities.get), probabilities

if __name__ == "__main__":
    humidity = float(input("Enter humidity (%): "))
    temperature = float(input("Enter temperature (C): "))
    prediction, probabilities = predict_weather(humidity, temperature)
    print("\nPredicted weather:", prediction)
    for label, probability in probabilities.items():
        print(f"{label}: {probability:.3f}")
    print("Note: model parameters are illustrative, not trained weather data.")
