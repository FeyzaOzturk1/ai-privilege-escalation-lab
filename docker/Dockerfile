# Reproduces the ANALYSIS (parses the raw logs and regenerates the tables and
# figure). It does NOT run the live VM experiment — that needs UTM + macOS.
FROM python:3.12-slim

WORKDIR /app

# Install runtime deps first for better layer caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project.
COPY src/ ./src/
COPY benchmarks/ ./benchmarks/
COPY figures/ ./figures/
COPY docs/ ./docs/

# Default: regenerate results.csv, results.md and the figure from the raw logs.
CMD ["python", "src/reproduce.py"]
