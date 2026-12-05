#!/usr/bin/env python3
"""Write the cat's one-line review to the output path."""
import os
from pathlib import Path

LINE = (
    "Great staff, awful management: dinner runs late, doors exist, "
    "and my 3am hallway sprint earned a performance review."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "the review must fit in one short line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
