#!/usr/bin/env python3
"""Focused check for Question 13 (R28-T058)."""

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


def run_python_with_stdin(code: str, stdin_data: str) -> str:
    proc = subprocess.run(
        [sys.executable, "-c", code],
        input=stdin_data,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def main() -> None:
    md_text = DOC_PATH.read_text(encoding="utf-8")
    code = extract_question_solution(md_text, 13)

    cases = [
        ("published_example", "hello world! 123\n", "LETTERS 10\nDIGITS 3\n"),
        ("smallest_supported_input", "a1\n", "LETTERS 1\nDIGITS 1\n"),
        ("empty_result_contrast", "\n", "LETTERS 0\nDIGITS 0\n"),
        ("punctuation_only_contrast", "!\n", "LETTERS 0\nDIGITS 0\n"),
    ]
    recorded = []
    for name, inp, expected in cases:
        actual = run_python_with_stdin(code, inp)
        assert actual == expected, f"{name}: expected {expected!r}, got {actual!r}"
        recorded.append(
            {
                "name": name,
                "input": inp,
                "expected_stdout": expected,
                "actual_stdout": actual,
            }
        )

    results = {
        "task_id": "R28-T058",
        "question": 13,
        "python_version": sys.version,
        "cases": recorded,
        "status": "PASS",
    }
    OUT_PATH.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print("R28-T058 check PASSED")


if __name__ == "__main__":
    main()
