#!/usr/bin/env python3
"""Late excuse, rider edition: the bike behaved, that was the delay.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = (
    "Sorry I'm late — my motorbike started on the first try this morning, "
    "so I had to sit there a full minute just respecting the miracle "
    "before I could ride."
)
LIMIT = 200  # gate one line 1-200; twist: it worked, so he waited


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
