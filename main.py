#!/usr/bin/env python3
"""The funniest reason for running late, from a rider at street level.

Writes one line to entry.txt in the make.fun output directory.
Standard library only, deterministic, no network. 153 characters,
inside the 200 gate.
"""
import os

# Street-level scene: a motorbike that usually needs three kicks and a
# prayer started first try, so the rider owed the moment a full minute.
OPENING = "Sorry I'm late — my motorbike started on the first try this morning,"
TWIST = "so I had to sit there a full minute just respecting the miracle before I could ride."

ENTRY = OPENING + " " + TWIST
MAX_CHARS = 200  # gate: one line, 1-200 characters


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
