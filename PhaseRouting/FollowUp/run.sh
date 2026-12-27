#!/usr/bin/env bash
# Run from a disposable copy. Rewrites generated files here.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MPLCONFIGDIR="$PWD/.mpl" XDG_CACHE_HOME="$PWD/.mpl"
mkdir -p "$MPLCONFIGDIR"
g++ -std=c++17 -O3 -fopenmp -fPIC -shared star.cpp -o star.so
python3 certificate.py > certificate.log &
pid=$!
python3 binary.py > grid.log
python3 edge.py > edge.log
python3 tests.py > design.log
python3 figures.py
wait "$pid"
python3 boundary.py
python3 boundary_checks.py
python3 verify.py
