# Small Retail Enterprises in Italy: A Regional Comparison

Course project for **Programming for Social Data Science** at the University of Milan.

## Research question

How is regional GDP per capita associated with the share of retail enterprises employing fewer than 10 persons across Italian regions?

The analysis uses 2023 observations for 19 regions and the autonomous provinces of Trento and Bolzano/Bozen. It will examine associations, not causal effects.

## Repository contents

- `report/report.tex` — report source.
- `report/assets/` — title-page image.
- `report/build.sh` — report build script.
- `report.pdf` — compiled report.
- `AI_PROMPTS.md` — selected AI prompts translated into English.
- `data/` — raw source responses and the prepared regional dataset.
- `scripts/prepare_regional_data.py` — reproducible data preparation.
- `eurostat_dataset/Annexes/` — previously downloaded background documentation.

The course instructions and their translation are kept locally and excluded from Git. The project includes descriptive statistics and an exploratory linear regression.

## Prepare the data

For the descriptive analysis, create a Python virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In VS Code, select `.venv/bin/python` using **Python: Select Interpreter**.

```bash
python3 scripts/prepare_regional_data.py
```

The script uses the saved source responses and writes `data/processed/italian_retail_regions_2023.csv`. See `data/README.md` for sources, definitions and territorial code matching.

To check the prepared data without modifying it, run `python3 scripts/check_regional_data.py`.

## Descriptive analysis

After installing the dependencies, run:

```bash
.venv/bin/python scripts/descriptive_statistics.py
```

The script prints summary statistics and territories with the lowest and highest values. Each territory has equal weight; standard deviation uses the sample formula. It saves a scatter plot to `report/assets/gdp_and_retail_scatter.png` without a regression line. Running it again overwrites that plot.

For the exploratory linear regression, its conventional confidence interval and a sensitivity check excluding Bolzano/Bozen, run `.venv/bin/python scripts/regression_analysis.py`. This also saves a plot with pointwise 95% confidence intervals for the fitted mean to `report/assets/gdp_retail_regression_ci.png` and a residual plot to `report/assets/regression_residuals.png`. The descriptive script saves a separate scatter plot with the fitted line.

## Build the report

Install `latexmk`, XeLaTeX, and the LaTeX packages used by the report, then run from the project root:

```bash
bash report/build.sh
```

The final PDF is written to `report.pdf`; intermediate files remain in the ignored `report/build/` directory. In VS Code, LaTeX Workshop can run the configured build recipe.

## Title-page attribution

The university wordmark is cropped from Giorgio Marchetti's [La Statale presentation template](https://www.overleaf.com/latex/templates/la-statale-universita-degli-studi-di-milano-unimi-presentation/ykkwvfdbqydr), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It has been adapted for this report's title page. University names and logos may also be subject to separate trademark or branding rules.
