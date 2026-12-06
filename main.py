"""Best One Line of Python entry.

Writes a single line of Python to /output/entry.txt. The line itself is
the entry: it computes the birthday paradox exactly and prints the
surprising result -- in a room of just 23 strangers, two of them share
a birthday more often than not (50.7%).
"""

import os

ENTRY = 'print(f"23 strangers share a birthday with probability {1-__import__(\'math\').prod(1-i/365 for i in range(23)):.1%}")'
# The product (1 - i/365) for i in 0..22 is the chance all 23 birthdays
# differ; one minus that is the chance of a match. No imports at the top:
# the entry line must stand alone, so it imports math inline.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The entry is one line of code, not a program with arguments: write
    # it verbatim, no trailing newline, so the gate counts exactly 116 chars.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 characters"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
