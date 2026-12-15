#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a late excuse that
stands alone and lands on first read.

The scene is tiny and complete: a man walking a
tortoise, a narrator stuck behind them, and a moral
brake stronger than any traffic. Overtaking a
tortoise is physically trivial and socially
impossible -- the punchline names that absurd
politeness as the real reason for being late, which
is unexpected, vivid and quotable in one sentence.

Gate: UTF-8 text of 1 to 200 characters, not only
whitespace. Pure standard library, deterministic, no
network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I got stuck behind a man "
    "walking a tortoise, and overtaking them felt "
    "like a hate crime."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is
    # what we wrote -- one tortoise, one man, and a
    # narrator too polite to overtake either of them.
    # The delay was never traffic; it was manners.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
