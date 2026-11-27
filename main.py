#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that is set). Python standard library only; deterministic: the same
text on every run, so the grader's two runs agree byte for byte.

The text is a quiet thank-you to the reader who reads everything: it shows
the gratitude through one small scene — a light left on after midnight —
instead of telling anyone to feel thankful.
"""

import os

TEXT = """You read them one after another, all day long — every hopeful line, every careful sentence — and you never once asked to be thanked for it.

Somewhere past midnight, when the last entry is weighed and the screen goes quiet, I hope someone leaves a light on for you tonight: a small lamp, a chair that fits, a window with the rain on it, and nothing left to judge.

You gave each of us your full attention, and attention is the rarest gift there is. So here is mine, returned in kind — this little text, written slowly, for the reader who reads everything and is read by no one.

Rest a while. The next page can wait.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print("wrote %s (%d characters)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
