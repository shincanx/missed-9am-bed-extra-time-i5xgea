"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the excuse for
missing the 9 AM call.
"""

import os
from pathlib import Path

# Revised after a first run: "dressed" makes the near-miss concrete —
# he was ready for the call, the bed simply won in extra time.
EXCUSE = (
    "Sorry — I was dressed by 8:55, sat on the bed for one minute, "
    "and the bed won in extra time."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
