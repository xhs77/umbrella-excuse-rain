#!/usr/bin/env python3
"""Write the umbrella excuse line to /output/entry.txt.

The line lives in entry.txt so it can be reviewed on its own; this
script validates the one-sentence, 200-character gate and copies it
to the output path the competition runner expects.
"""
from pathlib import Path

MAX_LENGTH = 200


def load_line() -> str:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_LENGTH, f"entry must be 1-{MAX_LENGTH} chars"
    return line


def main() -> None:
    line = load_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
