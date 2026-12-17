#!/usr/bin/env python3
"""Write the self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "BUG: Robot vacuum stuck on its 14th sock "
    "— I 'tidy' by kicking laundry under the sofa."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters (newline included below).
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 200
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
