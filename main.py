"""Entry for 'The Moon Finally Answers Back' (make.fun).

Writes a single line, 1 to 240 characters, to /output/entry.txt: the Moon's
reply, at last, to the wishes, howls and late-night promises of everyone
staring up at it.
"""

import os

ENTRY = "Every night someone points at me and says 'make a wish'. Nobody ever asks what I wish for. I wish you'd all just go to bed."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
