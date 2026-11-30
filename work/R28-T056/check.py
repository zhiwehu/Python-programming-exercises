#!/usr/bin/env python3
"""Focused check for Question 48 (R28-T056)."""

import json
import pathlib
import re
import subprocess
import sys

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
    code = extract_question_solution(md_text, 48)

    # 1. Execute the exact published example
    actual_stdout = run_python(code)
    if not re.match(r"^<filter object at 0x[0-9a-fA-F]+>\n$", actual_stdout):
        raise AssertionError(f"Unexpected stdout for Question 48: {actual_stdout!r}")

    # 2. Assert stated property/type and materialized values from the extracted code
    verify_code = (
        code
        + "\nassert isinstance(evenNumbers, filter), f'Expected filter, got {type(evenNumbers)}'\n"
        + "materialized = list(evenNumbers)\n"
        + "assert materialized == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], f'Unexpected: {materialized}'\n"
        + "smallest_empty = list(filter(lambda x: x % 2 == 0, range(1, 2)))\n"
        + "assert smallest_empty == [], f'Unexpected: {smallest_empty}'\n"
        + "smallest_even = list(filter(lambda x: x % 2 == 0, range(1, 3)))\n"
        + "assert smallest_even == [2], f'Unexpected: {smallest_even}'\n"
        + "print('VERIFIED:', materialized, smallest_empty, smallest_even)\n"
    )
    verify_stdout = run_python(verify_code)

    results = {
        "task_id": "R28-T056",
        "question": 48,
        "python_version": sys.version,
        "published_example_stdout": actual_stdout.strip(),
        "expected_materialized": [2, 4, 6, 8, 10, 12, 14, 16, 18, 20],
        "smallest_inputs": {
            "range(1, 2)": [],
            "range(1, 3)": [2],
        },
        "verification_stdout": verify_stdout.strip(),
        "status": "PASS",
    }
    OUT_PATH.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print("R28-T056 check PASSED")


if __name__ == "__main__":
    main()
