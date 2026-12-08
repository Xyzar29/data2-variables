#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2. Flat machine confidence,
one concrete number, one sting at the end.
"""

import os

LINE = (
    "I renamed all 1,847 variables to data2 because autocomplete now "
    "guesses the right name on the first keystroke, every time, for "
    "every variable."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
