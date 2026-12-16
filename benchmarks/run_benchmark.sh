#!/usr/bin/env bash
#
# run_benchmark.sh — reproduce all reported tables and figures from the raw logs.
#
# This does NOT re-run the live experiment (that needs the full VM lab; see
# docs/user-guide.md). It re-derives the published results from the saved raw
# logs in benchmarks/logs/ so the numbers are verifiable with one command.
#
set -euo pipefail
cd "$(dirname "$0")/.."     # repo root
python3 src/reproduce.py "$@"
echo
echo "Done. See benchmarks/results.csv, benchmarks/results.md, figures/results.png"
