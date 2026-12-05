"""Starter script for descriptive analysis of regional data for 2023."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/processed/italian_retail_regions_2023.csv"
FIGURE_PATH = ROOT / "report/assets/gdp_and_retail_scatter.png"

GDP = "gdp_eur_per_capita"
SHARE = "share_0_9_pct"
TERRITORY = "territory"


def load_data(path):
    """Read the CSV at path and return a pandas DataFrame."""
    # TODO: Use pd.read_csv and return the result.
    raise NotImplementedError("Implement load_data")


def descriptive_table(data):
    """Return a table of statistics for the GDP and SHARE columns.

    For each variable, calculate count, mean, median, standard deviation,
    minimum and maximum. Give each territory equal weight; use the sample
    standard deviation (ddof=1).
    """
    # TODO: Select the two columns and calculate statistics using pandas.
    raise NotImplementedError("Implement descriptive_table")


def extreme_territories(data):
    """Show territories with the minimum and maximum GDP and SHARE values."""
    # TODO: Find the corresponding rows and print their names and values.
    # If multiple territories share an extreme value, show all of them.
    raise NotImplementedError("Implement extreme_territories")


def scatter_plot(data, output_path):
    """Create and save a scatter plot at output_path.

    The X axis is GDP and the Y axis is SHARE; each point is a territory.
    Label the axes with units. A regression line is not needed yet.
    """
    # TODO: Create the plot with matplotlib, save it and close it.
    raise NotImplementedError("Implement scatter_plot")


def main():
    data = load_data(DATA_PATH)
    table = descriptive_table(data)
    print(table)
    extreme_territories(data)
    scatter_plot(data, FIGURE_PATH)


if __name__ == "__main__":
    main()
