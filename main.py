#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a dog's point of view.

The entry is deliberately deterministic: every run writes exactly the
same single line (plus a trailing newline) to ``/output/entry.txt``,
creating the output directory first if it does not already exist.
"""

from pathlib import Path

LINE = (
    "★★★★☆ She tells Zoom, \"Sorry, that's just my dog,\" when I bark once "
    "in my own house; docked a star—but she mutes herself to whisper "
    "\"good boy,\" so I'd book again."
)


def main() -> None:
    # Safeguard: the review must stay a single line within the limit.
    assert "\n" not in LINE, "review must be exactly one line"
    assert len(LINE) <= 199, f"review is {len(LINE)} characters, over the 199 limit"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
