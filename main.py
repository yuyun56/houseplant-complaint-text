"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one short line to /output/entry.txt (and prints it): the text
message your houseplant sends after a week without water. Standard
library only.
"""

import os

# Day-count texting voice, brittle dignity, and one leaf doing the
# paperwork; the cactus is the witness who saw it coming.
LINE = (
    "day 7, still no water. i've written my will on a leaf — you get the "
    "brown parts. the cactus knows everything and, frankly, he's not surprised."
)


def validate(line):
    """One short, non-empty line a person would actually receive."""
    if "\n" in line or not line.strip():
        raise ValueError("complaint must be a single non-empty line")
    if len(line) > 199:
        raise ValueError(f"complaint is {len(line)} characters, over 199")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("complaint contains control characters")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass  # stdout still carries the line if /output is unavailable
    print(line)


if __name__ == "__main__":
    main()
