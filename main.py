#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

A single short, warm letter is written to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or /output when the variable is unset).
The letter is fixed text: the same on every run, with no randomness,
no network use and no clock reads, so the entry is fully deterministic.

Gate: the letter must be UTF-8 text of 1 to 700 characters.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry -- that hollow, sick feeling "
    "in your stomach right now? I've felt it too. It doesn't mean you're "
    "foolish. It means you cared about something and moved faster than you "
    "understood it.\n"
    "\n"
    "Here's the one thing I'd keep: only ever put in money you could watch "
    "disappear without it changing your life. Not a rule on a poster -- a "
    "promise you make to yourself before the excitement starts talking.\n"
    "\n"
    "You haven't ruined anything -- you've paid for a lesson most people "
    "pay far more to learn, and you learned it early, while the stakes were "
    "still small. Breathe. Step back. When you're ready, we'll go again -- "
    "slower, together."
)

MAX_CHARS = 700


def main():
    text = LETTER
    if not text.strip():
        raise SystemExit("letter is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "letter is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
