"""One-Line Office Joke Laugh-Off: write one joke to /output/entry.txt.

The joke is a single original line about office life (68 characters),
with the deadline at its centre. Standard library only.
"""

import os

JOKE = "The only deadline our whole team has never missed is the fire drill."


def validate(line):
    if not line.strip():
        raise ValueError("line must not be only white space")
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
