"""Writes one painfully funny expired-session line (<= 199 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Your session has expired. The draft was beautiful. We deleted it together, one "
    "'are you still there?' at a time. Please log in again."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
