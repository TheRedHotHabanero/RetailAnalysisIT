#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_dir"
mkdir -p "$project_dir/report/build"
latexmk -xelatex -interaction=nonstopmode -halt-on-error \
  -outdir="$project_dir/report/build" "$project_dir/report/report.tex"
cp "$project_dir/report/build/report.pdf" "$project_dir/report.pdf"
