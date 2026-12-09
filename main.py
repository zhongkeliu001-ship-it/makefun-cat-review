#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices, in the cat's own voice -- to /output/entry.txt.

Standard library only. No network, no input files, no secrets.
"""

from pathlib import Path

REVIEW = (
    "Five stars for the sunbeam, one star for the life choices: "
    "he sold his naps for meetings, his evenings for strangers, "
    "and still opens the tin late."
)


def main() -> None:
    assert REVIEW, "entry must not be empty"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "entry must be a single line"
    assert len(REVIEW) <= 199, "entry must be at most 199 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
