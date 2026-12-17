"""The Cat's One-Line Resignation Letter: one line, at most 25 words.

Judge brief, in order: a house cat formally resigns its job of
living with its human; the laugh; relatability (feeding, litter,
6 a.m. yowling, ignored affection); originality against stock
naps/boxes; formal register played straight. Gate: 1 to 200
characters, at most 25 words.

Shape: formal memo opening with the time first, then the real
friction (6 a.m. yowling for breakfast), then one legible bank
detail no neighbour can copy: Qiuqiu, the 3.5 kg Bichon, fed
first every time. The cat is the victim; the loss is breakfast
priority, repeated for seven years. No collar, clover or shop
arithmetic a stranger cannot read.
"""

import os

LINE = (
    "I resign effective 6 a.m.: seven years I yowled for breakfast, "
    "and Qiuqiu, the 3.5 kg Bichon, was fed first every time."
)


def get_line():
    # Revised once: cut the explanatory tail, sting last.
    # 22 words, inside the 25-word and 200-character gates.
    return LINE.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
