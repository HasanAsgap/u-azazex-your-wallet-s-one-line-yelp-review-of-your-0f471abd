"""Your Wallet's One-Line Yelp Review of Your Spending.

A worn-out wallet rates the person who keeps emptying it, in one
English line of at most 199 characters, written to /output/entry.txt.
"""

import os

REVIEW = (
    "★★☆☆☆ Would not recommend: tipped a delivery app at 2:13 a.m., "
    "pays monthly for a meditation app unused since March, and calls "
    "every receipt 'an investment in morale.'"
)


def main() -> None:
    line = REVIEW.strip()
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line and line == REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
