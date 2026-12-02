#!/usr/bin/env python3
"""Write the contest artifact (entry.txt) deterministically.

The recipe lives in entry.txt beside this script. We copy those exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), so every run writes
identical output, and we re-check the gate first: UTF-8 text, 1-600
characters, not only white space.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
MAX_CHARS = 600


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("entry.txt is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry.txt is {len(text)} chars, gate allows 1-{MAX_CHARS}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")

    print(f"wrote {target} ({len(text)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
