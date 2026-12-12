#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending entry.

The wallet has kept every receipt: three streaming services nobody
opens, heroic 2 a.m. tipping, and then the audacity to call itself
empty as if the leather spent the money on its own.
"""

import os

LINE = (
    "One star. He pays for three streaming services he never opens, "
    "tips like a king at 2 a.m., and calls me 'empty' like I did "
    "this to myself. I was there. I saw the cart."
)

# The sealed gate accepts at most 199 characters.
LIMIT = 199


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the wallet's review must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
