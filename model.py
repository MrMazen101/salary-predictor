"""Predict salary from years of experience: python model.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

ROOT = Path(__file__).resolve().parent
MAX_YEARS = 12  # The data stops at 10.5 years, so longer careers would be a guess.


def load_salaries():
    data = pd.read_csv(ROOT / "data" / "salaries.csv")
    return data[["YearsExperience"]], data["Salary"]


def build(degree=1):
    return make_pipeline(PolynomialFeatures(degree, include_bias=False), StandardScaler(), LinearRegression())


def typical_error(degree):
    """Predict each person with a model trained on everyone else, and average the misses."""
    years, salary = load_salaries()
    predicted = cross_val_predict(build(degree), years, salary, cv=LeaveOneOut())
    return float(np.abs(predicted - salary).mean())


def predict(model, text):
    """Turn what the user typed into a salary. Raise ValueError with a message they can act on."""
    try:
        years = float(text)
    except ValueError:
        raise ValueError("Enter a number, for example 4.5") from None
    if not 0 <= years <= MAX_YEARS:
        raise ValueError(f"Enter a number from 0 to {MAX_YEARS}")
    return float(model.predict(pd.DataFrame({"YearsExperience": [years]}))[0])


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    X, y = load_salaries()
    for degree in range(1, 7):
        print(f"Degree {degree}: average miss ${typical_error(degree):,.0f}")
    grid = pd.DataFrame({"YearsExperience": np.linspace(0, MAX_YEARS, 200)})
    figure, axis = plt.subplots(figsize=(8, 4.4))
    axis.scatter(X["YearsExperience"], y / 1000, color="#2563eb", label="People in the data", zorder=3)
    for degree, color, name in [(1, "#f97316", "Straight line"), (6, "#94a3b8", "Degree 6 curve")]:
        axis.plot(grid["YearsExperience"], build(degree).fit(X, y).predict(grid) / 1000, color=color, label=name)
    axis.set(xlabel="Years of experience", ylabel="Salary (thousands)", ylim=(0, 160))
    axis.spines[["top", "right"]].set_visible(False)
    axis.legend()
    figure.tight_layout()
    (ROOT / "docs").mkdir(exist_ok=True)
    figure.savefig(ROOT / "docs" / "fit.png", dpi=130)


if __name__ == "__main__":
    main()
