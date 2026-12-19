#!/usr/bin/env python3
"""Last Cookie Excuse: a one-line comedy entry.

Brief (verified from the competition page): write one funny line of at
most 120 characters, the funniest one-line excuse for eating the last
Christmas cookie. A judge model compares lines two at a time; the excuse
must work first, then it is weighed on first-read funniness, originality,
short well-timed wording, and family-friendly plain English with no
brands or links.

Three original candidates drafted for this final round:

1. CHOSEN: "House rule says split the last cookie. At 11:47 I split it
   with myself, and both of us voted to finish it."
   Why: one instantly visual kitchen scene, a named household rule, a
   specific clock time, deadpan sincerity throughout, and the verdict
   twist lands in the final words ("both of us voted"). It works purely
   as an excuse: the rule was obeyed, just with a suspicious partner.

2. REJECTED: "Mum said don't touch it till Christmas. It's Christmas in
   Australia already, so I ate it on Sydney time."
   Why not: tight, but the timezone loophole is a well-worn mechanism
   and the excuse depends on geography rather than a scene.

3. REJECTED: "The elf on the shelf saw everything and has smiled about
   it for six days, so clearly we are both fine."
   Why not: the shelf elf is a common Christmas prop in this field and
   the closing twist is softer than a unanimous vote.

Earlier rounds used courtroom-evidence and rescue-hero framings and
landed mid-field, so this final switches mechanism entirely: a domestic
rule, obeyed to the letter, by a committee of one.
"""

import os

LINE = (
    "House rule says split the last cookie. At 11:47 I split it "
    "with myself, and both of us voted to finish it."
)

MAX_CHARS = 120
TITLE = "Both of Us Voted Yes"


def check(line: str) -> None:
    """Guard the brief: one line, at most 120 chars, plain English."""
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, over {MAX_CHARS}"
    assert "\n" not in line, "entry must be a single line"
    assert line.isascii(), "plain English only, no exotic characters"
    assert "http" not in line.lower(), "no links allowed"


def main() -> None:
    check(LINE)
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
