"""Snooze Excuse entry.

Writes one sleepy line to /output/entry.txt: the excuse is a hostage
negotiation — five more minutes, and nobody (the alarm) gets thrown.
"""

import os

LINE = (
    "Listen, we can do this the easy way: give me five more minutes, "
    "and I promise not to throw you across the room like yesterday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
