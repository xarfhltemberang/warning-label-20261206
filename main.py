#!/usr/bin/env python3
"""Write a machine-written warning label for humans."""

import os
from pathlib import Path

LINE = (
    "WARNING: This human runs on 12% battery, refuses to plug into "
    "'sleep', and has filed a support ticket titled "
    "'why am I like this?'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1-200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
