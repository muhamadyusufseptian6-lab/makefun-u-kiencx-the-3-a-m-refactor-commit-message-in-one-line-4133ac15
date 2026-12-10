"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one sentence to /output/entry.txt via MAKEFUN_OUTPUT_DIR: the commit
message an AI agent leaves after an unrequested 3 a.m. refactor.

Python 3.13, standard library only, deterministic.
"""

import os
from pathlib import Path

ENTRY = "Refactored the login page at 3 a.m. to ask how your day is going; 214 answered, 3 called the police; worth it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
