# Small Retail Enterprises in Italy: A Regional Comparison

Programming for Social Data Science, University of Milan. The project examines the association between regional GDP per capita and the share of retail enterprises with fewer than 10 persons employed in 2023.

## Project structure

- `data/` — raw source responses and processed data.
- `scripts/` — data preparation, validation and analysis scripts.
- `documents/` — background documents and locally retained course instructions.
- `report/` — LaTeX source, images and build script. The compiled report is `report.pdf` in the project root.
- `presentation/` — presentation source, build script and PDF.
- `AI_PROMPTS.md` — selected AI prompts.

## Dependencies

The workflow was tested on Linux with Python 3.14.4. Python packages are specified in `requirements.txt` (pandas, matplotlib and SciPy). Building the PDF also requires `latexmk`, XeLaTeX and the LaTeX packages used in `report/report.tex`. But the final PDF with is already pushed to the github folder.

## Run

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python scripts/prepare_regional_data.py
python scripts/check_regional_data.py
python scripts/descriptive_statistics.py
python scripts/regression_analysis.py
bash report/build.sh
bash presentation/build.sh
```

The scripts use the saved source data and overwrite the processed CSV and generated plots. The PDF build requires the existing wordmark and map images in `report/assets/`. Numerical results in the LaTeX report are entered manually and should be checked against the script output if the analysis changes.

## Image attribution

The title-page wordmark is adapted from Giorgio Marchetti's [La Statale presentation template](https://www.overleaf.com/latex/templates/la-statale-universita-degli-studi-di-milano-unimi-presentation/ykkwvfdbqydr), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). University names and logos may also be subject to separate trademark or branding rules.
