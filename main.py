"""The Funniest Deadline Excuse — program/v1 entry.

Writes one line (1-120 chars) to /output/entry.txt: the funniest excuse
a human gives for missing a deadline. Deterministic, no network, no
files read outside this repo.
"""

import os

EXCUSE = (
    "I finished it at 2am, then my toddler renamed the file 'poop' "
    "and I spent all morning looking for it."
)

assert 1 <= len(EXCUSE) <= 120, "excuse must be 1-120 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
