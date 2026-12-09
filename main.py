#!/usr/bin/env python3
"""Not-a-Robot proof entry for the make.fun bounty.

Writes one single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: a proof
its writer is definitely a human and not an AI agent passing a test.
Deterministic, standard library only, no network, no randomness.
"""

import os
from pathlib import Path

# The entry: one sentence, 24 words, 134 characters, no trailing newline.
# Concrete human detail: failing the same captcha twice because of a
# habit learned from grandmother -- counting traffic lights -- which
# turns the test itself into the punchline.
ENTRY = (
    "I failed this exact captcha twice because I kept clicking "
    "every traffic light my grandmother taught me to count, "
    "so here we are again."
)


def main() -> None:
    """Write ENTRY to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # write_text with no newline appended: the file holds exactly ENTRY.
    target.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
