"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

ENTRY = (
    "Grandma's scallion pancakes: roll, coil, roll again, then fry in "
    "yesterday's bacon fat till they blister and hiss. She calls the "
    "extra one 'for the ancestors' — then eats it herself."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == ENTRY, "entry.txt read-back mismatch"
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
