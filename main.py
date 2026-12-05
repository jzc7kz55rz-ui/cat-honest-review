"""Your Cat's Honest Review of You entry.

Writes one funny line to /output/entry.txt: the honest review a cat
would give its human. It covers all four beats the judge weighs --
late food, shut doors, the laptop that is now a bed, and the 3 a.m.
zoomies curfew -- in a three-star review, inside the 120-character
gate.
"""

import os

ENTRY = "Three stars: food's late, doors stay shut, laptop's a decent bed, 3 a.m. zoomies curfew is a disgrace."
MAX_CHARS = 120  # the gate accepts 1..120 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
