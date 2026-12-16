#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry.

Writes exactly one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, else $OUTPUT_DIR, else /output).
"""

import os
from pathlib import Path

LINE = "Don't remove 'we'll fix it Sunday' — it's held up the porch, the car, and this marriage since 2019."


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
