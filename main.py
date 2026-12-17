#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny, original, family-friendly excuse (<=120 chars)
for eating the last Christmas cookie to /output/entry.txt.

Gate (per competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 120 characters, not only white space. The line is checked before
writing and the file is re-read after writing so a bad entry can never
be produced silently.
"""

import os

LINE = "The last cookie and I had a staring contest. It blinked first, so I ate it."


def validate(line: str) -> None:
    """Enforce the competition gate: 1-120 chars, one line, no links."""
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry must be 1-120 chars, got {len(line)}"
    assert "http" not in line.lower(), "entry must not contain links"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what the judge will read must match the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE, f"round-trip mismatch: {written!r}"
    print(f"entry.txt written ({len(written)} chars): {written}")


if __name__ == "__main__":
    main()
