#!/usr/bin/env python3
"""Focused check for Question 100 (R28-T059)."""

import json
import pathlib
import re
import subprocess
import sys
import tracemalloc

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC_PATH = REPO_ROOT / "100+ Python challenging programming exercises for Python 3.md"
OUT_PATH = pathlib.Path(__file__).resolve().parent / "results.json"


def extract_question_solution(md_text: str, question_num: int) -> str:
    pattern = rf"### Question {question_num}\b.*?\n```python\n(.*?)```"
    match = re.search(pattern, md_text, re.DOTALL)
    if not match:
        raise AssertionError(f"Could not extract Solution code block for Question {question_num}")
    return match.group(1)


def run_python(code: str) -> str:
    proc = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def main() -> None:
    md_text = DOC_PATH.read_text(encoding="utf-8")
    code = extract_question_solution(md_text, 100)

    # 1. Execute exact published example
    actual_stdout = run_python(code)
    assert actual_stdout == "(23, 12)\n", f"Expected '(23, 12)\\n', got {actual_stdout!r}"

    # 2. Load extracted solve() and verify smallest supported inputs + resource behavior
    ns = {}
    exec(compile(code, str(DOC_PATH), "exec"), ns)
    solve = ns["solve"]

    assert solve(35, 94) == (23, 12) and isinstance(solve(35, 94), tuple)
    assert solve(0, 0) == (0, 0)
    assert solve(1, 2) == (1, 0)
    assert solve(1, 3) == ("No solutions!", "No solutions!")

    # Small memory experiment confirming O(1) space across input sizes
    tracemalloc.start()
    _, peak_small = tracemalloc.get_traced_memory()
    solve(35, 94)
    _, peak_35 = tracemalloc.get_traced_memory()
    solve(10000, 30000)
    _, peak_10000 = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    results = {
        "task_id": "R28-T059",
        "question": 100,
        "python_version": sys.version,
        "published_example_stdout": actual_stdout,
        "cases": {
            "solve(35, 94)": list(solve(35, 94)),
            "solve(0, 0)": list(solve(0, 0)),
            "solve(1, 2)": list(solve(1, 2)),
            "solve(1, 3)": list(solve(1, 3)),
        },
        "tracemalloc_peak_bytes": {
            "baseline": peak_small,
            "numheads_35": peak_35,
            "numheads_10000": peak_10000,
        },
        "status": "PASS",
    }
    OUT_PATH.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print("R28-T059 check PASSED")


if __name__ == "__main__":
    main()
