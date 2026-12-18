#!/usr/bin/env python3
"""The cat has left an out-of-office note on the fridge door, signed with a paw."""
import os

NOTE = (
    "Out of office until further notice. The dog is covering my shifts, "
    "the plant is covering my dignity, and the 4 a.m. screaming has been "
    "rescheduled to 4 a.m."
)
LIMIT = 200


def deliver() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert 0 < len(NOTE) <= LIMIT
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    deliver()
