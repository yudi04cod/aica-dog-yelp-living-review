#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a dog's point of view."""

from pathlib import Path

LINE = (
    "★★★★☆ She tells Zoom, \"Sorry, that's just my dog,\" when I bark once "
    "in my own house; docked a star—but she mutes herself to whisper "
    "\"good boy,\" so I'd book again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
