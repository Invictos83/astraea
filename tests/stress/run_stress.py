"""
CLI stress runner for Astreya.

This script is intended to be run MANUALLY from command line.
It must NOT be collected or executed by pytest.

Usage:
    python tests/stress/run_stress.py <N>

Examples:
    python tests/stress/run_stress.py 1000
    python tests/stress/run_stress.py 2000
    python tests/stress/run_stress.py 5000

Notes:
- This script sends real HTTP requests to a running FastAPI server.
- For fixed baseline stress (1000 runs), use:
      python -m tests.stress_test
"""

if __name__ != "__main__":
    raise RuntimeError(
        "run_stress.py is a manual CLI stress script and must not be imported or run by pytest"
    )

import sys
import time
import requests

API_URL = "http://127.0.0.1:8000/chat"


def main() -> None:
    try:
        total_runs = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    except ValueError:
        print("ERROR: number of runs must be an integer")
        sys.exit(1)

    errors = 0
    start = time.time()

    for i in range(1, total_runs + 1):
        try:
            r = requests.post(API_URL, json={"text": "stress test input"})
            if r.status_code != 200:
                errors += 1
        except Exception:
            errors += 1

        if i % 100 == 0:
            print(f"{i}/{total_runs} completed")

    end = time.time()

    print("==== RESULT ====")
    print("Runs:", total_runs)
    print("Errors:", errors)
    print("Time:", round(end - start, 2), "sec")


if __name__ == "__main__":
    main()
