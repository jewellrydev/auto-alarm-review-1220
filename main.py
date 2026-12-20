"""Entry for the funniest one-line alarm clock review contest.

The review below is written as a five-star verdict from an owner
whose pet has taken the morning routine into her own paws. Running
this module writes the single entry line to the contest output file
and echoes it, with its character count, to standard output.
"""

import os

LINE = "Five stars: its 6:30 shriek made my cat file a noise complaint, so now she wakes me at 6:29 just to watch it fail."
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the entry line, followed by a newline, to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
