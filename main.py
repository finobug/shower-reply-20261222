"""Shower reply entry writer."""

import os
from pathlib import Path

TEXT = "I replied perfectly in the shower, out loud, with hand gestures; sadly my phone was in the kitchen and never got the memo."


def main() -> None:
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
