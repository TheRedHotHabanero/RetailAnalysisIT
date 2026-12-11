"""Exploratory OLS regression and sensitivity analysis for the regional data."""

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from descriptive_statistics import DATA_PATH, GDP, ROOT, SHARE, TERRITORY, load_data

CONFIDENCE_FIGURE_PATH = ROOT / "report/assets/gdp_retail_regression_ci.png"
RESIDUAL_FIGURE_PATH = ROOT / "report/assets/regression_residuals.png"


def confidence_plot(data, output_path):
    """Plot the OLS line and pointwise 95% confidence intervals for its mean."""
    x = data[GDP].to_numpy() / 10000
    y = data[SHARE].to_numpy()
    fit = stats.linregress(x, y)
    residuals = y - (fit.intercept + fit.slope * x)
    variance = np.sum(residuals ** 2) / (len(x) - 2)
    grid = np.linspace(x.min(), x.max(), 200)
    fitted = fit.intercept + fit.slope * grid
    standard_error = np.sqrt(variance * (1 / len(x) + (grid - x.mean()) ** 2 / np.sum((x - x.mean()) ** 2)))
    margin = stats.t.ppf(0.975, len(x) - 2) * standard_error

    figure, axis = plt.subplots(figsize=(8, 5))
    axis.scatter(x * 10000, y, alpha=0.8, label="Territories")
    axis.plot(grid * 10000, fitted, color="darkred", label="OLS regression line")
    axis.fill_between(grid * 10000, fitted - margin, fitted + margin,
                      color="darkred", alpha=0.2, label="Pointwise 95% CI for mean")
    bolzano = data.loc[data[TERRITORY] == "Bolzano/Bozen"].iloc[0]
    axis.annotate("Bolzano/Bozen", (bolzano[GDP], bolzano[SHARE]),
                  xytext=(-12, 12), textcoords="offset points", ha="right",
                  arrowprops={"arrowstyle": "->", "color": "black"})
    axis.set_xlabel("GDP per capita (current euros per inhabitant)")
    axis.set_ylabel("Retail enterprises with 0–9 persons employed (%)")
    axis.set_title("Italian territories, 2023")
    axis.grid(True, alpha=0.3)
    axis.legend()
    figure.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=300)
    plt.close(figure)


def residual_plot(data, output_path):
    """Plot observed minus fitted share against GDP for the full OLS model."""
    x = data[GDP].to_numpy()
    y = data[SHARE].to_numpy()
    fit = stats.linregress(x, y)
    residuals = y - (fit.intercept + fit.slope * x)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.scatter(x, residuals, alpha=0.8)
    #horizontal line at zero to indicate where residuals would be if the model fit perfectly
    axis.axhline(0, color="darkred", linestyle="--", label="Zero residual")
    axis.set_xlabel("GDP per capita (current euros per inhabitant)")
    axis.set_ylabel("Residual (percentage points)")
    axis.set_title("OLS residuals by GDP per capita, 2023")
    axis.grid(True, alpha=0.3)
    axis.legend()
    figure.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=300)
    plt.close(figure)


def summarize(data, label):
    x = data[GDP] / 10000  # Express the slope per 10,000 euros.
    y = data[SHARE]
    fit = stats.linregress(x, y)
    degrees_of_freedom = len(data) - 2

    # ppf is percent point function, the inverse of cdf: for a given probability, 
    # return the corresponding value
    # and 0.975 instead 0.95 is used because of two-sided test tail
    critical = stats.t.ppf(0.975, degrees_of_freedom)
    lower = fit.slope - critical * fit.stderr
    upper = fit.slope + critical * fit.stderr
    residuals = y - (fit.intercept + fit.slope * x)
    residual_variance = (residuals ** 2).sum() / degrees_of_freedom
    print(f"\n{label} (n={len(data)}):")
    print(f"Intercept: {fit.intercept:.6f}; slope per 10,000 euros: {fit.slope:.6f}")
    print(f"Slope standard error: {fit.stderr:.6f}; 95% CI: [{lower:.6f}, {upper:.6f}]")
    print(f"t({degrees_of_freedom}) = {fit.slope / fit.stderr:.6f}; two-sided p = {fit.pvalue:.6g}")
    print(f"R-squared: {fit.rvalue ** 2:.6f}; residual variance: {residual_variance:.6f}")


def main():
    data = load_data(DATA_PATH)
    summarize(data, "All territories")

    # sensitivity check excluding Bolzano/Bozen, which is an outlier in both 
    # GDP and share of small retail enterprises
    without_bolzano = data.loc[data[TERRITORY] != "Bolzano/Bozen"]
    if len(without_bolzano) != len(data) - 1:
        raise ValueError("Expected exactly one Bolzano/Bozen observation")
    summarize(without_bolzano, "Sensitivity check excluding Bolzano/Bozen")
    confidence_plot(data, CONFIDENCE_FIGURE_PATH)
    print(f"\nConfidence-band plot saved to: {CONFIDENCE_FIGURE_PATH}")
    residual_plot(data, RESIDUAL_FIGURE_PATH)
    print(f"Residual plot saved to: {RESIDUAL_FIGURE_PATH}")


if __name__ == "__main__":
    main()
