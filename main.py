"""Houseplant's Complaint, One Line.

Writes a single line of text from a houseplant to its owner after
a week without water.
"""

import os

ENTRY_TEXT = "Day seven. My soil is dust, my leaves are paper, and you just watered your coffee."


def write_entry(path: str, text: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(output_path, ENTRY_TEXT)


if __name__ == "__main__":
    main()
