#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One-Star Review, Written by the Cat".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT = "One star. Human stares at glowing rectangle all day, yet my warm laptop seat remains cruelly occupied by 'work.'\n"
MAX_CHARS = 130
MAX_WORDS = 25


def main() -> None:
    body = TEXT.rstrip("\n")
    if len(body) > MAX_CHARS:
        raise ValueError("entry exceeds the gate limit")
    if len(body.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the word guide")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    # Read back and confirm the file on disk is exactly the intended review.
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
