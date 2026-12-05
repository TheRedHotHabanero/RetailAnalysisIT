# Small Retail Enterprises in Italy: A European Comparison

Course project for **Programming for Social Data Science** at the University of Milan.

## Research question

How is GDP per capita associated with the share of small enterprises in retail trade across European countries, and how does Italy compare with the pattern observed across those countries?

The definition of small enterprises, data sources, years, and countries are provisional and subject to verification. The analysis will examine associations, not causal effects.

## Repository contents

- `report/report.tex` — report source.
- `report/assets/` — title-page image.
- `report/build.sh` — report build script.
- `report.pdf` — compiled report.
- `AI_PROMPTS.md` — selected AI prompts translated into English.
- `.vscode/settings.json` — LaTeX Workshop build configuration.

The course instructions and their translation are kept locally and excluded from Git. Data and analysis code have not yet been added.

## Build the report

Install `latexmk`, XeLaTeX, and the LaTeX packages used by the report, then run from the project root:

```bash
bash report/build.sh
```

The final PDF is written to `report.pdf`; intermediate files remain in the ignored `report/build/` directory. In VS Code, LaTeX Workshop can run the configured build recipe.

## Title-page attribution

The university wordmark is cropped from Giorgio Marchetti's [La Statale presentation template](https://www.overleaf.com/latex/templates/la-statale-universita-degli-studi-di-milano-unimi-presentation/ykkwvfdbqydr), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It has been adapted for this report's title page. University names and logos may also be subject to separate trademark or branding rules.
