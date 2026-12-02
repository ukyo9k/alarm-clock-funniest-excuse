#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line -- the excuse an alarm clock gives its owner for
failing to wake them -- to /output/entry.txt.

The line is a single sentence with a comic pause before the punch:
the clock did not oversleep, it called in sick out of solidarity
after watching its owner stay up till 4am.
"""

import os

EXCUSE = "You stayed up till 4am watching videos \u2014 so I called in sick out of solidarity."

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Return the entry line, checked against the competition gate."""
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 100, f"entry is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main():
    line = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and confirm exactly what was written.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match"


if __name__ == "__main__":
    main()
