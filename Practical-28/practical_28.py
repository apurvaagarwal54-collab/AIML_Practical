"""Practical 28: Illustrate underfitting and overfitting with model complexity."""

try:
    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.linear_model import LinearRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.metrics import mean_squared_error
except ImportError:
    print("Install dependencies: pip install numpy matplotlib scikit-learn")
    raise SystemExit(0)

rng = np.random.default_rng(7)
X = np.linspace(0, 1, 30).reshape(-1, 1)
y = np.sin(2 * np.pi * X).ravel() + rng.normal(0, 0.20, len(X))
x_test = np.linspace(0, 1, 200).reshape(-1, 1)
y_true = np.sin(2 * np.pi * x_test).ravel()

degrees = [1, 4, 15]
plt.scatter(X, y, label="Training observations")
for degree in degrees:
    model = make_pipeline(PolynomialFeatures(degree), LinearRegression())
    model.fit(X, y)
    prediction = model.predict(x_test)
    train_error = mean_squared_error(y, model.predict(X))
    test_error = mean_squared_error(y_true, prediction)
    print(f"Degree {degree:2d}: training MSE={train_error:.3f}, test MSE={test_error:.3f}")
    plt.plot(x_test, prediction, label=f"Degree {degree}")
plt.plot(x_test, y_true, "--", label="True function")
plt.xlabel("X")
plt.ylabel("y")
plt.title("Bias-Variance Tradeoff: Polynomial Model Complexity")
plt.legend()
plt.show()
