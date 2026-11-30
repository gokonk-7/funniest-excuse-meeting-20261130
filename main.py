#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single line — the funniest excuse for skipping a meeting —
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local runs).

The angle: a calendar double-booking with yourself. Everyone has been
double-booked, and everyone has blocked focus time on their own
calendar, so the excuse is absurd yet sounds exactly like something a
real person would send. The punchline is the loyalty: you can't let
either of you down. No traffic, no sickness, no dead Wi-Fi, no cat —
the meeting itself is the conflict, and you are the other attendee.
"""

import os
import sys
from pathlib import Path

# The gate (kit competition.yaml / RULES.txt): /output/entry.txt must be
# UTF-8 text of 1 to 140 characters, not only white space, one line.
MIN_CHARS = 1
MAX_CHARS = 140

ENTRY = (
    "Sorry, my calendar booked me into a meeting with myself at the "
    "same time, and I can't let either of us down."
)


def validate_entry(line: str) -> str:
    """Enforce the competition gate; exit non-zero with a reason if it fails."""
    text = line.strip()
    if not text:
        sys.exit("gate fail: entry is empty")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        sys.exit(
            f"gate fail: entry is {len(text)} chars, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        sys.exit("gate fail: entry is only white space")
    if "\n" in text or "\r" in text:
        sys.exit("gate fail: entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"gate fail: entry is not valid UTF-8: {exc}")
    return text


def main() -> int:
    line = validate_entry(ENTRY)

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the gate counts every character in the file.
    out_path.write_text(line, encoding="utf-8")

    print(f"Wrote {len(line)} chars to {out_path}:")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
