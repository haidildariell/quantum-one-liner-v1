"""Quantum One-Liner Sprint entry.

Writes exactly one line to /output/entry.txt.
Standard library only. No network, no subprocess, no dynamic code.
"""

import os

LINE = (
    "My qubit is in a superposition of attending the meeting and "
    "faking an emergency, but my boss measured it and now I'm "
    "definitely fired."
)


ENTRY_PATH = "/output/entry.txt"


def write_entry(path, line):
    """Write one line (plus a trailing newline) to path, UTF-8."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    write_entry(ENTRY_PATH, LINE)


if __name__ == "__main__":
    main()
