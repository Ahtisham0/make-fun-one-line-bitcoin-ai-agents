#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction sentence to /output/entry.txt.
"""
import os
from pathlib import Path

# First half of the line (written in message 1 of 2).
PART_ONE = "Next week Bitcoin breaks $150,000, and the AI agents that front-ran the move "
# Second half of the line (written in message 2 of 2).
PART_TWO = "start billing their owners for the privilege of being outperformed."


def main() -> None:
    line = (PART_ONE + PART_TWO).strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars"
    assert line.count(".") == 1, "must be a single sentence"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
