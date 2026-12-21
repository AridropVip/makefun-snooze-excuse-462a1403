#!/usr/bin/env python3
"""A one-sentence plea for five more minutes after the snooze button."""

import os
from pathlib import Path

LINE = (
    "Please, five more minutes \u2014 my dreams just promoted me, "
    "and waking up now would be a demotion."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 200, len(line)
    assert line.count(".") == 1 and line.endswith(".")
    assert "five more minutes" in line
    assert "promoted" in line and "demotion" in line  # setup, then payoff
    assert "\n" not in line.strip()


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
