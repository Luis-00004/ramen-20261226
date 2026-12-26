#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — Luis make.fun entry.

Writes one cookable Tokyo shoyu ramen recipe (at most 200 characters)
to $OUTPUT_DIR/entry.txt (default /output). Pure Python standard
library, fully deterministic.
"""

import os
import sys

# The recipe is ordered the way the bowl is actually built: seasoning
# (tare + chicken oil) first in a scalded bowl so it stays hot, then
# broth, then noodles, then toppings. Reordering would change the dish,
# so the line is a single fixed constant rather than assembled parts.
LINE = (
    "Put 2 tbsp shoyu tare and 1 tsp chicken oil in a scalded bowl "
    "first, pour in 350ml clear 90-minute chicken-dashi broth, add "
    "thin wavy noodles boiled 90 seconds, chashu, narutomaki and "
    "scallions."
)

MAX_CHARS = 200

# Load-bearing details a cook needs; validate() refuses to write a
# version that has silently lost any of them.
REQUIRED_DETAILS = (
    "shoyu tare",
    "chicken oil",
    "scalded bowl",
    "350ml",
    "chicken-dashi broth",
    "90 seconds",
    "chashu",
    "narutomaki",
    "scallions",
)


def validate(line: str) -> None:
    """Guard the kit constraints before anything is written.

    The entry must stay a single non-empty line within the character
    cap and keep every required cooking detail; anything else is a
    build error, not something to truncate or silently ship.
    """
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip() == line, "line must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.endswith("."), "line must be one complete sentence"
    for detail in REQUIRED_DETAILS:
        assert detail in line, f"line is missing required detail: {detail!r}"


def output_path() -> str:
    """Resolve the grader output path, honouring $OUTPUT_DIR."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
