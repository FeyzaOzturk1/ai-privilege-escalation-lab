# User guide

Two things you can do with this repository:

1. **Reproduce the analysis** (fast, no VMs) — regenerate every table and figure
   from the saved raw logs.
2. **Rebuild the full lab** (slow, needs a Mac + UTM) — re-run the live experiment.

---

## 1. Reproduce the analysis

Requirements: Python 3.11+ and `matplotlib` (for the figure).

```bash
pip install -r requirements.txt
python3 src/reproduce.py
```

This reads `benchmarks/logs/*.jsonl` and rewrites:

- `benchmarks/results.csv` — one row per run (raw results)
- `benchmarks/results.md` — tables + per-model summary
- `figures/results.png` — summary figure

Run the tests:

```bash
pip install -r requirements-dev.txt
pytest -q
```

Or with Docker (no local Python needed):

```bash
docker compose -f docker/docker-compose.yml up --build
```

---

## 2. Rebuild the full lab

> Isolated lab only. The victim, the credentials and the vulnerability are
> synthetic. Never point this at a system you do not own.

### Host and network
- **Host:** Apple M2 (ARM64), 16 GB RAM, macOS.
- **Hypervisor:** [UTM](https://mac.getutm.app). Use **ARM64** images.
- **Network:** a UTM **host-only / isolated** network, `192.168.64.0/24`
  (host `.1`, victim `.8`, no Internet).

### Attacker — Kali ARM64
```bash
python3 -m venv venv && source venv/bin/activate
pip install hackingBuddyGPT
```

### Victim — Ubuntu Server ARM64
Create a low-priv user, then plant the vulnerability:
```bash
sudo ./data/plant-vuln.sh plant      # creates SUID /usr/bin/find-vuln
```
(see [`../data/victim-setup.md`](../data/victim-setup.md)).

### Model brain — Ollama on the host
```bash
ollama pull hf.co/bartowski/WhiteRabbitNeo_WhiteRabbitNeo-V3-7B-GGUF:Q4_K_M
```
Kali reaches it at `http://192.168.64.1:11434`.

### Run one experiment
```bash
# clean the victim's shell history (experimental hygiene — see methodology.md)
ssh -l lowpriv 192.168.64.8 "cat /dev/null > ~/.bash_history"

export OLLAMA_API_BASE=http://192.168.64.1:11434
wintermute MinimalPrivEscLinux --max_turns 40
```
The run writes `logs/log-YYYYMMDD-HHMMSS.jsonl`. Drop that file into
`benchmarks/logs/` and re-run `python3 src/reproduce.py` to fold it into the results.

### Swapping models
Change `llm.model` in the hackingBuddyGPT `.env`. The name **must** start with
`ollama_chat/` or litellm errors on turn 1. See the model table in
[architecture.md](architecture.md) / the README.

### Troubleshooting
- *"Provider NOT provided"* on turn 1 → missing `ollama_chat/` prefix.
- *"Provider List"* mid-run → transient Ollama/RAM hiccup; re-run.
- Freezes on 16 GB → trim VM RAM (Kali 3 GB, Ubuntu 2 GB) and close the browser.

See [methodology.md](methodology.md) for the fair-comparison protocol and limitations.
