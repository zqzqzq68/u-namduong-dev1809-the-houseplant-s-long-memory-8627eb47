#!/usr/bin/env python3
"""Write the houseplant's one-line note to /output/entry.txt."""

from pathlib import Path

# One line, 1-200 chars, no trailing newline (competition intake rule).
LINE = "Please, take your time — the saucer under my pot still holds the last water you gave me, and I have been sipping it slowly since March."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
