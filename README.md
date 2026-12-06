# SIS 4 — Simple performance test

Load test of a small local server (`target.py`) with Locust.
Everything runs on `127.0.0.1` — **no public sites, no systems I do not own.**

Full write-up: [REPORT.md](REPORT.md) · AI appendix: [AI-usage.md](AI-usage.md)

## Files

| File | What it is |
|---|---|
| `target.py` | The system under test: 10 workers, 3 endpoints of different cost (`/search` deliberately slow) |
| `locustfile.py` | Workload model: 60% list, 30% detail, 10% search, think time 0.5–1.5 s |
| `run_tests.py` | Runs Locust headless at 50 / 100 / 150 / 200 / 300 users, 60 s each, saves CSVs to `results/` |
| `summarize.py` | Builds the results table from the CSVs (p50 / p95 / p99, throughput, error rate) |
| `results/` | Raw Locust CSVs from my run |

## How to reproduce

Requires Python 3.10+.

```bash
pip install -r requirements.txt

# terminal 1 — the target
python target.py

# terminal 2 — the test (about 5 minutes)
python run_tests.py
python summarize.py
```

Custom levels: `python run_tests.py 20 40 60`. Shorter runs: set `RUN_TIME=30s`.
Close other heavy programs while measuring: the load generator and the target share one machine.
