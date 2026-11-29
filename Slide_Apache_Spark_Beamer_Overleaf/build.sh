#!/bin/sh
# One command from this folder or its parent: ./build.sh [main|application|demo|backup]
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
entry=${1:-main}
case "$entry" in main|application|demo|backup) ;; *) echo 'Use: ./build.sh [main|application|demo|backup]' >&2; exit 2;; esac
mkdir -p build
if command -v latexmk >/dev/null 2>&1 && command -v xelatex >/dev/null 2>&1; then
    latexmk -xelatex -outdir=build "$entry.tex" > "build/$entry.compiler.txt" 2>&1
elif command -v xelatex >/dev/null 2>&1; then
    for pass in 1 2 3; do
        xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$entry.tex" > "build/$entry.compiler.txt" 2>&1
    done
else
    tex_engine=${TECTONIC:-tectonic}
    if ! command -v "$tex_engine" >/dev/null 2>&1; then
        if [ -x /private/tmp/spark-tex/tectonic ]; then tex_engine=/private/tmp/spark-tex/tectonic;
        else echo 'Install XeLaTeX/latexmk or Tectonic; alternatively set TECTONIC=/path/to/tectonic.' >&2; exit 127; fi
    fi
    "$tex_engine" -k --keep-logs --outdir build "$entry.tex" > "build/$entry.compiler.txt" 2>&1
fi
cp "build/$entry.pdf" "$entry.pdf"
printf 'Created %s/%s.pdf\n' "$PWD" "$entry"
