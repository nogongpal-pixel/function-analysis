#!/usr/bin/env bash
# Build from the checked-in figures. Results are copied only after two successful passes.
set -eu
root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
build="$root/build"
mkdir -p "$build"
cd "$root/paper"
export SOURCE_DATE_EPOCH=1798416000
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME="$build/font-cache"
mkdir -p "$XDG_CACHE_HOME"
for pass in 1 2; do
  if ! xelatex -halt-on-error -interaction=nonstopmode -output-directory="$build" research.tex > "$build/latex-$pass.log"; then
    tail -n 40 "$build/latex-$pass.log"
    exit 1
  fi
done
if grep -E 'Missing character:|Overfull \\[hv]box' "$build/latex-2.log"; then
  echo 'Check the typesetting diagnostics above.' >&2
  exit 1
fi
cp "$build/research.pdf" "$root/research.pdf"
echo "Wrote $root/research.pdf"
