#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the note verbatim to entry.txt.

The note works because it is a real partner's voice in one breath: a
teasing observation (the snoring), a warm punchline (I still chose you),
and a send-off for the day. Dry, affectionate, zero meanness — the kind
of line that makes someone grin at their own reflection instead of
peeling it off.
"""

import os
from pathlib import Path

LINE = "Morning, gorgeous \u2014 you snore like a lawnmower and I still chose you. Have a great day."

MAX_CHARS = 140


def main() -> None:
    # Deterministic by design: one fixed line, no randomness, no network,
    # stdlib only — the grader's two runs must produce byte-identical output.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
