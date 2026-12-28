"""Pillow complaint one-liner entry.

Writes the single complaint line to the grader output file.
"""

import os

LINE = (
    "You slide your charging phone underneath me, turning my memory foam "
    "into a slow cooker for your skull."
)
OUTPUT_PATH = "/output/entry.txt"


def render_entry():
    """Return the entry as UTF-8 bytes, exactly one line, no newline."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line outside the 1-160 character gate")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    return LINE.encode("utf-8")


def write_entry(path, payload):
    """Write payload directly to path and make it world-readable.

    The grader may run this as a different user than the one that
    checks the output, so the mode is forced to 0644. A chmod
    failure must not fail the run, hence the guarded call.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    write_entry(OUTPUT_PATH, render_entry())


if __name__ == "__main__":
    main()
