#!/usr/bin/env python3
"""Typing dots, then nothing: one line, 112 characters."""
import os
from pathlib import Path

ENTRY = (
    "He typed so long I ironed a shirt for a date he hadn't asked me on yet; "
    "the dots died, so I wore it to buy eggs."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
