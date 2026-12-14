#!/usr/bin/env python3
"""Write the honest excuse to /output/entry.txt.

Tuesday's meeting, Wednesday's recovery, today's actual work.
"""
import os
from pathlib import Path

APOLOGY = "Sorry the deadline slipped:"
TUESDAY = "I spent Tuesday in a meeting about why we're behind,"
WEDNESDAY = "Wednesday recovering from it,"
TODAY = "and today doing the actual work."

EXCUSE_LINE = f"{APOLOGY} {TUESDAY} {WEDNESDAY} {TODAY}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
