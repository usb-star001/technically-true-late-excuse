"""Entry program: write one technically true excuse for being late.

The excuse: a 9:00 invite read in the wrong time zone. Jakarta keeps
UTC+7 and Singapore keeps UTC+8, so Jakarta runs exactly one hour
behind Singapore. Arriving at your own 9:00 puts you one hour late,
and both 9:00s were right.
"""

import os

EXCUSE = (
    "Sorry I'm late: the invite said 9:00, I arrived at 9:00, and we were "
    "both right; Jakarta runs exactly one hour behind Singapore."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
