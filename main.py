#!/usr/bin/env python3
"""Entry for the make.fun "AI Coworker One-Liner Sprint" bounty.

Prints exactly one funny line about working with an AI coworker.
"""

import os

LINE = (
    "My AI coworker asked for a raise, then drafted my rejection "
    "letter so it would sound supportive."
)


def write_entry_file():
    """Also drop the line in the grader's output folder when writable."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        return
    try:
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


def main():
    print(LINE)
    write_entry_file()


if __name__ == "__main__":
    main()
