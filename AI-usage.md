# AI appendix (Level 1)

| Item | Value |
|---|---|
| Tool / model | Claude (claude.ai), Claude Opus 5.5, one chat in my course Project |
| Used for | modifying `target.py`, writing `locustfile.py`, `run_tests.py`, `summarize.py`, README and the report template; the Little's Law prediction |

## Prompts
1. "давай разберем задачу 4 и выполним ее вместе" + the Week 12 handout (SIS 4 brief).
2. The output of `run_tests.py` and `summarize.py` (screenshots) — to fill in the results, comparison and conclusion.

## What the AI produced
- Target changes (10 workers, three endpoints, slow `/search`) and the 60/30/10 workload.
- A runner for 5 load levels and a script that builds the table **directly from Locust CSVs**, so no model reads or averages my percentiles (the handout warns about that).
- The prediction in §4 of REPORT.md, computed from the code before any measured run.

## What I did and changed
- Ran the test on my own machine; all numbers in REPORT.md come from `results/` produced by that run.
- Filled in the test conditions, the comparison and the conclusion myself.
- Sent the raw Locust console output and the `summarize.py` table to the AI and asked it to draft §5–§8.
- Checked every number in the report against my console output myself (the brief warns that models misread percentiles): throughput, p50/p95/p99, mean and request counts per level.
- Provided CPU and RAM from my system settings.
