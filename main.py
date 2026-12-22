#!/usr/bin/env python3
"""Forgetting to reply excuse, perfect shower reply never reaching the phone angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'I replied perfectly in the shower, out loud, with hand gestures; sadly my phone was in the kitchen and never got the memo.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
