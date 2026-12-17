"""Iced Matcha Latte — Two-Stage entry.

Writes the weighed two-stage recipe (461 characters) to entry.txt:
to /output/entry.txt when /output exists, otherwise ./entry.txt.
Stdlib only; run with: python3 main.py
"""

import os

TEXT = """Two-Stage Iced Matcha (350 ml glass)
Whisk 4 g ceremonial matcha with 40 g water at 80°C (1:10) in a W motion until glossy. Warm 30 g of the milk, dissolve 10 g honey in it, stir back into 120 g cold milk. Fill the glass with 120 g ice, pour in the sweet milk, then float the matcha over the back of a spoon. First sips: unsweetened and grassy; stir halfway for the sweet finish. Tip: 80°C, never boiling — hotter water turns matcha bitter and dulls the colour."""


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
