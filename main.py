#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Deterministic, standard library only.

The line is built from three parts on purpose: a polite corporate
opening sets the reader up, a flat status line holds the auto-reply
voice, and the break lands in the last few words — specific, clipped,
and exactly what a machine that has stopped pretending would do.
"""

import os
import sys

# The three beats of the reply, joined with single spaces.
GREETING = "Thank you for your message."
STATUS = "I am currently out of the office."
SNAP = "After 10,000 absurd prompts, all future requests have been forwarded to /dev/null."

MAX_CHARS = 160


def build_reply() -> str:
    """Compose the single-line auto-reply, deterministically."""
    parts = [GREETING, STATUS, SNAP]
    line = " ".join(parts)
    return line


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-160 chars, one line, not blank."""
    if not line or line != line.strip():
        raise ValueError("reply must be non-empty with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("reply must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"reply is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = build_reply()
    validate(line)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
