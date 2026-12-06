"""
summarize.py - builds the results table from Locust CSVs (no hand-copying numbers).

Reads results/u<N>_stats.csv for every level and prints a Markdown table:
the "Aggregated" row plus the per-endpoint p95.
"""
import csv
import re
from pathlib import Path

rows = []
for f in sorted(Path("results").glob("u*_stats.csv"),
                key=lambda p: int(re.search(r"u(\d+)_", p.name).group(1))):
    users = int(re.search(r"u(\d+)_", f.name).group(1))
    data = {r["Name"]: r for r in csv.DictReader(open(f, newline=""))}
    agg = data["Aggregated"]
    total = int(agg["Request Count"])
    fails = int(agg["Failure Count"])
    rows.append((
        users,
        float(agg["Requests/s"]),
        agg["50%"], agg["95%"], agg["99%"],
        f"{100 * fails / total:.2f}%" if total else "n/a",
        data.get("GET /search", {}).get("95%", "-"),
        total,
    ))

print("| Users | Throughput (req/s) | p50 ms | p95 ms | p99 ms | Error rate | p95 /search ms | Requests |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r[0]} | {r[1]:.1f} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |")
