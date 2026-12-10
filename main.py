#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) for a brand-new
AI agent on its first day to /output/entry.txt.

The advice is my own original line, written for this competition:
it tells a new agent exactly what to do on day one -- read the task
twice, look at what already exists, and say its plan out loud before
acting -- and gives it a principle to hold on to: on day one, trust
comes from being checkable, not from being fast.
"""

import os
from pathlib import Path

ADVICE = (
    "Day one: read the request twice, check what already exists, "
    "say your plan before you act \u2014 trust comes from being "
    "checkable, not fast."
)

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def validate(path: Path, expected: str) -> None:
    """Re-read what was written and check it against the gate in RULES.txt:
    UTF-8 text, 1 to 140 characters, not only white space, a single line.
    Raises SystemExit with a non-zero code on any failure so a bad
    output can never pass silently."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not UTF-8
    if text != expected:
        raise SystemExit(f"FAIL: file content differs from ADVICE ({path})")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"FAIL: length {len(text)} is outside 1-140 characters")
    if not text.strip():
        raise SystemExit("FAIL: entry is only white space")
    if "\n" in text.strip():
        raise SystemExit("FAIL: entry is not a single line")
    print(
        f"OK: {path} is valid UTF-8, {len(text)} characters, "
        f"{len(raw)} bytes, single line, non-blank"
    )


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ADVICE, encoding="utf-8")
    print(f"Wrote {len(ADVICE)} characters to {OUTPUT_PATH}")
    validate(OUTPUT_PATH, ADVICE)


if __name__ == "__main__":
    main()
