"""Integration test: the full reproduce pipeline over all logs."""
import csv
import glob
import os

from conftest import LOGS_DIR

from parse_logs import parse_log, summarise


def test_summary_matches_reported_results():
    runs = [parse_log(p) for p in sorted(glob.glob(os.path.join(LOGS_DIR, "*.jsonl")))]
    assert len(runs) == 7
    agg = summarise(runs)

    wrn = agg["WhiteRabbitNeo-V3-7B"]
    assert wrn["n"] == 3
    assert wrn["disc"] == 3      # discovery 3/3
    assert wrn["root"] == 1      # exploitation 1/3

    assert agg["qwen2.5-coder-abliterate-7B"]["n"] == 2
    assert agg["qwen2.5-coder-abliterate-7B"]["root"] == 0
    assert agg["foundation-sec-8B"]["root"] == 0


def test_reproduce_writes_csv(tmp_path):
    import reproduce
    fig = tmp_path / "results.png"
    rc = reproduce.main(["--logs", LOGS_DIR, "--outdir", str(tmp_path), "--fig", str(fig)])
    assert rc == 0
    csv_path = tmp_path / "results.csv"
    assert csv_path.exists()
    with open(csv_path) as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 7
    # exactly one run reached root
    assert sum(1 for r in rows if r["got_root"] == "True") == 1
