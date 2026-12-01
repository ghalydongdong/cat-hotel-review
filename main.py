#!/usr/bin/env python3
"""Entry for make.fun's "Cat Hotel Review: One Line, No Mercy".

Writes the one-line review to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 155 characters, inside the
brief's 1-159 character limit.
"""

import os

ENTRY = (
    "Room service serves exactly one flavour, the staff sleep in the "
    "bed's best corner, and checkout is apparently never — ★★★★☆, "
    "would shed on the duvet again."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
