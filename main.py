#!/usr/bin/env python3
"""The Printer Finally Answers (variant 5).

One line, in the printer's own voice: a weary machine that answers a
thump the only way it can, with flat, literal bookkeeping. Pure
stdlib, deterministic, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "Every thump adds a page to your report. "
    "It is now 214 pages long. You did this to yourself."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
