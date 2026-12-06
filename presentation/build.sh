#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_dir"
mkdir -p presentation/build
latexmk -xelatex -interaction=nonstopmode -halt-on-error \
  -outdir=presentation/build presentation/slides.tex
cp presentation/build/slides.pdf presentation/slides.pdf
