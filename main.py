"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the excuse for
missing the 9 AM call.
"""

import os

# Revised after a first run: "dressed" makes the near-miss concrete —
# he was ready for the call, the bed simply won in extra time.
EXCUSE = (
    "Sorry — I was dressed by 8:55, sat on the bed for one minute, "
    "and the bed won in extra time."
)


def main() -> None:
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
