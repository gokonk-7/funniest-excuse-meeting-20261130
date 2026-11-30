#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun bounty entry.

Writes one line (under 140 characters) to /output/entry.txt: the
funniest excuse for skipping a meeting.

The angle: a calendar double-booking with yourself. Everyone has
been double-booked, and everyone has blocked focus time on their
own calendar - so the excuse is absurd, but it sounds exactly like
something a real person would text. The twist is the loyalty:
you can't let either of you down. No traffic, no sickness, no
dead Wi-Fi, no cat: the meeting itself is the conflict, and you
are the other attendee.
"""

import os
from pathlib import Path

LINE = "Sorry, my calendar booked me into a meeting with myself at the same time, and I can't let either of us down."


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 140, f"entry is {len(text)} chars, must be 140 or fewer"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}:")
    print(text)


if __name__ == "__main__":
    main()
