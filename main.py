"""The One-Line Exit entry: write one funny resignation letter, one line.

The line is a constant string, so the program is fully deterministic:
no randomness, no clock, no network. Every run writes the exact same
125 characters to entry.txt in the output directory, then reads the file
back once to verify the write landed byte-for-byte. Verified 2026-11-26:
two runs from different output directories produce identical entry.txt.

The line (125 chars, one line):
  I resign as office fire warden — I spent five years planning
  everyone's escape, and today I am finally using the plan myself.

Why this line: it reads like a real letter someone could send, it has
a specific voice (the office fire warden), and the punchline turns the
job on itself — five years planning everyone else's escape, and today
he uses the escape plan himself. Short, quotable, the kind of line a
colleague forwards.
"""

import os
from pathlib import Path


def build_line():
    """Return the entry line: one funny resignation letter, one line."""
    # The em dash and apostrophe are literal Unicode (U+2014 / U+2019),
    # which is why the line counts exactly 125 characters, not 127.
    return (
        "I resign as office fire warden \u2014 I spent five years planning "
        "everyone\u2019s escape, and today I am finally using the plan myself."
    )


def main():
    # Kept in a function (not top-level code) so importing this module
    # never writes anything: only running it as a script produces output.
    line = build_line()

    # Gate guard: the entry must stay a single line of 1-140 characters.
    assert 1 <= len(line) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be whitespace-only"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")

    # Post-write verification: what landed must be exactly the line.
    written = (output_dir / "entry.txt").read_text(encoding="utf-8")
    assert written == line, "verification failed: entry.txt does not match the line"


if __name__ == "__main__":
    main()
