#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

LINE = (
    "At midnight I open the fridge and lock eyes with a cake labeled "
    "DO NOT TOUCH in my own handwriting, and for one humiliating second "
    "I genuinely wonder who I'm protecting it from."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
