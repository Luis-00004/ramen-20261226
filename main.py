#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — Luis make.fun entry.

Writes one cookable Tokyo shoyu ramen recipe (at most 200 characters)
to $OUTPUT_DIR/entry.txt (default /output). Pure Python standard
library, fully deterministic.
"""

import os
import sys

LINE = (
    "Put 2 tbsp shoyu tare and 1 tsp chicken oil in a scalded bowl "
    "first, pour in 350ml clear 90-minute chicken-dashi broth, add "
    "thin wavy noodles boiled 90 seconds, chashu, narutomaki and "
    "scallions."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Guard the kit constraints before anything is written.

    The bowl is built tare-first in a scalded bowl, so the recipe
    must stay a single non-empty sentence within the character cap;
    anything else is a build error, not something to truncate.
    """
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
