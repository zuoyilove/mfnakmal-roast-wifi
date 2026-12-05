#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes the roast to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints the exact same bytes to stdout, with no trailing newline.
The gate wants UTF-8 text of 1-180 characters, non-blank, on one line.
"""

import os
import sys

# The roast, in three beats: the ghosting setup, the full-bars-no-internet
# contradiction everyone recognises, and the punchline landing on the
# catchphrase spoken at the exact moment the call drops.
PARTS = [
    "My Wi-Fi is the only thing in my flat that ghosts me on schedule ",
    "— full bars, no internet, and it always dies right when I say ",
    "'can you hear me now?'",
]
LINE = "".join(PARTS)

MAX_CHARS = 180


def main():
    text = LINE
    # Gate checks, each with its own plain message (RULES: entry.txt must
    # be UTF-8 text of 1-180 characters, not only whitespace, one line).
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Print exactly the entry text to stdout, byte-identical to the file:
    # no trailing newline, no size line, nothing else.
    sys.stdout.write(text)
    sys.stdout.flush()


if __name__ == "__main__":
    main()
