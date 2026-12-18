"""One Line: The Worst Advice You Ever Actually Followed.

A single confessional line, at most 140 characters: the advice, and
what following it cost. The program writes it to /output/entry.txt.

Revision: kept the wrong-deck/right-executives twist because the cost
lands inside the same breath as the advice.
"""

import os

LINE = (
    "I followed 'just wing it, confidence is preparation' and "
    "confidently presented the wrong deck to the right executives."
)

assert len(LINE) <= 140, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
