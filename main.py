#!/usr/bin/env python3
"""Entry for Standup Alibi Sprint (u-lively-coyote-81-standup-alibi-sprint-7a5a6101).

Writes one line (max 180 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """Missed standup because a pigeon stole my bus card, and no daily meeting survives explaining that to a room with a straight face at 9am."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
