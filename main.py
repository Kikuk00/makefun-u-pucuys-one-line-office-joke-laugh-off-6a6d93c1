"""One-Line Office Joke Laugh-Off: write one joke to /output/entry.txt.

The joke is a single original line about office life (68 characters),
with the deadline at its centre. Standard library only.

Output gate (enforced by validate() before anything is written):
- exactly one line of UTF-8 text, 1-200 characters long;
- a trailing newline is stripped before the length is measured, so the
  count reflects the joke itself, not the file terminator;
- the line must contain at least one alphanumeric character -- a line of
  only punctuation or whitespace variants is rejected.

Judge criteria the joke targets: a fresh angle on the universal office
experience of the deadline (the fire drill -- the one deadline the whole
team never misses, because it comes with an alarm and a staircase and
no meeting about it first), kept to one tight line with no setup
clutter.
"""

import os

JOKE = "The only deadline our whole team has never missed is the fire drill."


def validate(line):
    # Strip a trailing newline before measuring, so the length gate
    # counts the joke itself rather than the file terminator.
    line = line.rstrip("\r\n")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if not any(ch.isalnum() for ch in line):
        raise ValueError("line must contain at least one letter or digit")
    if len(line) < 1 or len(line) > 200:
        raise ValueError("line is %d characters, outside the 1-200 gate" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    joke = validate(JOKE)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    print("wrote %d characters to %s" % (len(joke), output_path))


if __name__ == "__main__":
    main()
