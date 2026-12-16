import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# make `src` importable as a package root
sys.path.insert(0, os.path.join(REPO_ROOT, "src"))

LOGS_DIR = os.path.join(REPO_ROOT, "benchmarks", "logs")
