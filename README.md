<p align="center">
  <img src="report/assets/unimi-smartest.png" alt="Università degli Studi di Milano" width="500">
</p>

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

The workflow was tested on Linux with Python 3.14.4. The Windows and macOS instructions are preliminary: the workflow and PDF build have not been tested on those systems. Python packages are specified in `requirements.txt` (pandas, matplotlib and SciPy). Building the PDF also requires `latexmk`, XeLaTeX and the LaTeX packages used in `report/report.tex`. The compiled PDFs are already included in the repository.

## Run on Linux or macOS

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

## Run on Windows (PowerShell)

From the project root, with Python installed and the `py` launcher available:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe scripts\prepare_regional_data.py
.\.venv\Scripts\python.exe scripts\check_regional_data.py
.\.venv\Scripts\python.exe scripts\descriptive_statistics.py
.\.venv\Scripts\python.exe scripts\regression_analysis.py
```

These commands do not require activating the environment. The analysis uses the same saved data on Windows, but this Windows workflow has not yet been tested.

The compiled PDFs are already included. To rebuild them in PowerShell, install a LaTeX distribution with XeLaTeX, `latexmk` and the required packages, and ensure the commands are on `PATH`. `latexmk` may also require Perl on Windows.

```powershell
New-Item -ItemType Directory -Force report\build, presentation\build | Out-Null
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=report/build report/report.tex
Copy-Item report\build\report.pdf report.pdf
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=presentation/build presentation/slides.tex
Copy-Item presentation\build\slides.pdf presentation\slides.pdf
```

The scripts use the saved source data and overwrite the processed CSV and generated plots. The PDF build requires the existing university logo and map images in `report/assets/`. Numerical results in the LaTeX report are entered manually and should be checked against the script output if the analysis changes.

## Image attribution

The university logo is reproduced from the [SMARTEST project website](https://sites.unimi.it/smartest/open-research-position-at-universita-degli-studi-di-milano/). University names and logos may be subject to copyright, trademark or branding rules.
