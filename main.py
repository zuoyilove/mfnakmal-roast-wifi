#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes the roast line to /output/entry.txt and prints exactly the same
text to stdout (byte-identical, no trailing newline).
Gate: UTF-8 text, 1-180 characters, not only whitespace, single line.
"""

import sys

LINE = (
    "My Wi-Fi is the only thing in my flat that ghosts me on schedule "
    "\u2014 full bars, no internet, and it always dies right when I say "
    "'can you hear me now?'"
)

MAX_CHARS = 180


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be blank"
    assert LINE.count("\n") == 0, "line must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    sys.stdout.write(LINE)


if __name__ == "__main__":
    main()
