"""The Funniest Gym Excuse — entry program.

Writes a single-line excuse for skipping the gym today to
/output/entry.txt. Gate: 1-280 UTF-8 characters, one line, non-blank.
"""

import sys
from pathlib import Path

# Payoff lands on the last words ("strictly no burpees"); one vivid,
# recognisable detail (injured by the app itself, not the workout).
LINE = (
    "I pulled a muscle just opening the gym app, so the doctor ordered "
    "rest, ice cream, and strictly no burpees."
)

LIMIT = 280


def check(line):
    problems = []
    if not line.strip():
        problems.append("blank")
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if len(line) > LIMIT:
        problems.append(f"{len(line)} chars over limit {LIMIT}")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    return line


def main():
    text = check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    assert back == text, "round-trip mismatch"
    print(f"entry ({len(text)} chars) -> {out}")


if __name__ == "__main__":
    main()
