"""
run_tests.py - runs the load test headless at several load levels and saves CSVs.

Usage (target.py must already be running in another terminal):
    python run_tests.py              # default levels: 50 100 150 200 300 users, 60 s each
    python run_tests.py 20 40 60     # custom levels
"""
import subprocess
import sys
from pathlib import Path

LEVELS = [int(x) for x in sys.argv[1:]] or [50, 100, 150, 200, 300]
RUN_TIME = __import__("os").environ.get("RUN_TIME", "60s")
HOST = "http://127.0.0.1:8000"
OUT = Path("results")
OUT.mkdir(exist_ok=True)

for users in LEVELS:
    spawn = max(10, users // 5)
    print(f"\n=== {users} users, spawn rate {spawn}/s, {RUN_TIME} ===")
    subprocess.run(
        [sys.executable, "-m", "locust", "-f", "locustfile.py", "--host", HOST,
         "--headless", "--users", str(users), "--spawn-rate", str(spawn),
         "--run-time", RUN_TIME, "--only-summary",
         "--csv", str(OUT / f"u{users}")],
        check=False,
    )

print("\nDone. Now run:  python summarize.py")
