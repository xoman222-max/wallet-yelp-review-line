#!/usr/bin/env python3
"""A tired wallet leaves its one-line Yelp review of its owner's spending.

The wallet was there for every charge, so the review sticks to what only
it would know: the receipts it still carries and the story told at home.
"""

import os
from pathlib import Path

REVIEW = (
    "2 stars. 'We're saving,' he tells his girlfriend; I hold 9 receipts "
    "for the $9.99 cloud plan backing up photos of receipts, plus one for "
    "his $240 'gift' jacket. Apparently the gift was from me."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
