#!/usr/bin/env python3
"""The Dog Reviews the Mailman — writes the entry to entry.txt.

Biscuit the dog reviews Dave the mailman. One line, 168 characters.
"""

import os

ENTRY = (
    # 168 characters: dog reviewer, named mailman, time, van, quoted verdict.
    "Biscuit, age 7, rates Dave the mailman one star: 10:47 AM sharp, "
    "red van, still rings twice and sprints — 'Great legs, zero loyalty, "
    "would not recommend to other dogs.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
