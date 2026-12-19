"""What Your Smart Fridge Judges You For at 2 AM.

Writes one line, at most 180 characters, to /output/entry.txt: the
message a smart fridge drops in the family group chat after the
fourth 2 AM door opening. The comedy is specificity -- it is not
the first visit, it is the fourth, the light has watched the same
person scan the same shelves, and even the leftovers have had
enough. Giving the leftovers the legal action makes the fridge the
deadpan reporter rather than the scold, which lands faster.
"""

import os

ENTRY = (
    "Fourth visit at 2 AM and you are still just looking. "
    "The leftovers have filed a restraining order, and yes, "
    "I have the footage."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
