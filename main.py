"""Write the wallet's one-line Yelp review to the output file."""

import os
from pathlib import Path

LINE = (
    "★★☆☆☆ I have held three gym memberships, a loyalty card for a shop "
    "that closed in 2021, and exactly one emergency twenty he spent on "
    "tacos. The leather held up. The management did not."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + os.linesep, encoding="utf-8")


if __name__ == "__main__":
    main()
