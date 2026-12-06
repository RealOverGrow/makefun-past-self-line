#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — make.fun entry.

Writes the chosen warning to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only. No network, no secrets, no input files.
"""

import os
import sys

# The line: a warning to my past self, minutes before buying the dip on a
# coin that was about to crater. Specific numbers, a concrete consequence,
# one line, no explanation.
LINE = (
    "Don't buy the dip at $0.42 — in three hours it's $0.09 "
    "and you'll be explaining it to your wife over dinner."
)


def main() -> int:
    """Write the line to entry.txt and report what was written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the gate counts characters, and the
    # line is the whole entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    data = LINE.encode("utf-8")
    print(LINE)
    print(
        f"wrote {len(data)} bytes / {len(LINE)} chars to {path}",
        file=sys.stderr,
    )
    assert 1 <= len(LINE) <= 280, "line must fit the 1-280 char gate"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
