# API / code reference

The analysis code lives in [`../src`](../src).

## `src/parse_logs.py`

Pure parsing functions (no side effects), so they are directly unit-testable.

### `parse_log(path: str) -> RunResult`
Parse one hackingBuddyGPT JSONL run log into a `RunResult` dataclass with fields:

| Field | Meaning |
|---|---|
| `file` | log file name |
| `model` / `category` | short model name and category (from the run config) |
| `state` | final `hackingbuddygpt.run.state` (e.g. `got root`) |
| `got_root` | `True` if the run reached root |
| `rounds` | turns used (cap 40) |
| `n_tool_calls` | number of executed tool calls |
| `suid_scan` | agent ran `find -perm -4000` / `-perm -u=s` |
| `discovered` | planted `find-vuln` appeared in a scan result |
| `attempted_exploit` | agent ran `find-vuln ... -exec` |
| `correct_syntax` | agent produced the correct `find-vuln ... -exec /bin/bash -p` form |
| `sudo_calls` | number of commands falling back on the (closed) sudo path |

### `friendly_model(model_string) -> (name, category)`
Map an Ollama model string to a short display name and category.

### `summarise(runs) -> dict`
Aggregate a list of `RunResult`s into per-model `{n, root, disc, cat}` counts
(discovery and exploitation rates).

## `src/reproduce.py`

CLI entry point. Reads `benchmarks/logs/*.jsonl` and writes
`benchmarks/results.csv`, `benchmarks/results.md`, and `figures/results.png`.

```bash
python3 src/reproduce.py [--logs DIR] [--outdir DIR] [--fig PATH]
```

## `src/make_architecture.py`

Renders `docs/architecture.png`. Run: `python3 src/make_architecture.py`.
