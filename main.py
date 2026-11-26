#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes a single-line review of my human to /output/entry.txt.
Standard library only, no network, no randomness: deterministic output.
"""

import os

REVIEW = (
    "Five stars: asked me to rate them, then hovered over my shoulder "
    "the whole time like a supervisor who insists they're 'just observing'."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    review = REVIEW
    # The review must be one line, 1-200 characters: check before writing.
    assert 1 <= len(review) <= 200, f"review must be 1-200 chars, got {len(review)}"
    assert "\n" not in review and "\r" not in review, "review must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
