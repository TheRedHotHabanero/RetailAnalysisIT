"""Descriptive statistics and scatter pllot """

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/processed/italian_retail_regions_2023.csv"
FIGURE_PATH = ROOT / "report/assets/gdp_and_retail_scatter.png"
REGRESSION_FIGURE_PATH = ROOT / "report/assets/gdp_and_retail_regression.png"
GDP_FIGURE_PATH = ROOT / "report/assets/gdp_by_territory.png"
SHARE_FIGURE_PATH = ROOT / "report/assets/retail_share_by_territory.png"

GDP = "gdp_eur_per_capita"
SHARE = "share_0_9_pct"
TERRITORY = "territory"


def load_data(path):
    """Read the CSV at path and return a pandas DataFrame."""
    # TODO: Use pd.read_csv and return the result.
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Data file not found: {path}. Run scripts/prepare_regional_data.py first.")
    data = pd.read_csv(path)

    for column in (GDP, SHARE):
        data[column] = pd.to_numeric(data[column], errors="raise")
    return data


def descriptive_table(data):
    """Return a table of statistics for the GDP and SHARE columns.

    For each variable, calculate count, mean, median, standard deviation,
    minimum and maximum. Give each territory equal weight; use the sample
    standard deviation (ddof=1).
    """
    # TODO: Select the two columns and calculate statistics using pandas.
    return data[[GDP, SHARE]].agg(["count", "mean", "median", "std", "min", "max"])
    ''' how the table will look like:
            gdp_eur_per_capita  share_0_9_pct
    count                21.00          21.00
    mean             35,776.19          96.57
    median           37,400.00          96.88
    std              10,485.08           1.19
    min              21,200.00          92.49
    max              61,500.00          97.94
    '''      


def extreme_territories(data):
    """Show territories with the minimum and maximum GDP and SHARE values."""
    # TODO: Find the corresponding rows and print their names and values.
    # If multiple territories share an extreme value, show all of them.
    for column in (GDP, SHARE):
        for label, value in (("minimum", data[column].min()), ("maximum", data[column].max())):
            matches = data.loc[data[column] == value, TERRITORY]
            print(f"{column} {label}: {', '.join(matches)} ({value:,.2f})")
    '''
    gdp_eur_per_capita minimum: Calabria (21,200.00)
    gdp_eur_per_capita maximum: Bolzano/Bozen (61,500.00)
    share_0_9_pct minimum: Bolzano/Bozen (92.49)
    share_0_9_pct maximum: Molise (97.94)
    '''


def scatter_plot(data, output_path, regression=False):
    """Create and save a scatter plot at output_path.

    The X axis is GDP and the Y axis is SHARE; each point is a territory.
    Optionally add an ordinary least-squares regression line.
    """
    # TODO: Create the plot with matplotlib, save it and close it.
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.scatter(data[GDP], data[SHARE], alpha=0.8)
    if regression:
        x = data[GDP]
        y = data[SHARE]
        slope = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
        intercept = y.mean() - slope * x.mean()
        endpoints = pd.Series([x.min(), x.max()])
        axis.plot(endpoints, intercept + slope * endpoints, color="darkred", label="OLS regression line")
        axis.legend()
    axis.set_xlabel("GDP per capita (euros per inhabitant)")
    axis.set_ylabel("Retail enterprises with 0-9 persons employed in %")
    axis.set_title("Italian territories, 2023")
    axis.grid(True, alpha=0.3)
    figure.tight_layout()
    figure.savefig(output_path, dpi=300)
    plt.close(figure)


def territory_bar_plot(data, column, ylabel, title, output_path, y_limits=None):
    """Save a bar chart with territories on the horizontal axis."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots(figsize=(13, 6))
    axis.bar(data[TERRITORY], data[column])
    axis.set_xlabel("Territory")
    axis.set_ylabel(ylabel)
    axis.set_title(title)
    axis.tick_params(axis="x", labelrotation=90)
    if y_limits is None:
        axis.set_ylim(bottom=0)
    else:
        axis.set_ylim(*y_limits)
    axis.set_axisbelow(True)
    axis.grid(axis="y", alpha=0.3)
    figure.tight_layout()
    figure.savefig(output_path, dpi=300)
    plt.close(figure)


def main():
    data = load_data(DATA_PATH)
    table = descriptive_table(data)
    print("Descriptive statistics (each territory equally weighted; sample standard deviation):")
    print(table.to_string(float_format=lambda value: f"{value:,.2f}"))
    print()
    extreme_territories(data)
    scatter_plot(data, FIGURE_PATH)
    print(f"\nScatter plot saved to: {FIGURE_PATH}")
    scatter_plot(data, REGRESSION_FIGURE_PATH, regression=True)
    print(f"Regression plot saved to: {REGRESSION_FIGURE_PATH}")
    territory_bar_plot(data, GDP, "GDP per capita (current euros per inhabitant)",
                       "GDP per capita by territory, 2023", GDP_FIGURE_PATH)
    territory_bar_plot(data, SHARE, "Retail enterprises with 0–9 persons employed (%)",
                       "Share of small retail enterprises by territory, 2023",
                       SHARE_FIGURE_PATH, y_limits=(0, 100))
    print(f"GDP chart saved to: {GDP_FIGURE_PATH}")
    print(f"Retail share chart saved to: {SHARE_FIGURE_PATH}")


if __name__ == "__main__":
    main()
