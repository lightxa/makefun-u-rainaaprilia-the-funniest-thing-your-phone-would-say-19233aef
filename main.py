#!/usr/bin/env python3
"""u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef entry.

Writes the funniest line a phone could say if it could talk to
/output/entry.txt. Python 3.13, standard library only, deterministic,
no network at runtime. Outside the grader's container the
MAKEFUN_OUTPUT_DIR environment variable stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The gate reads the file as UTF-8 text of 1 to 200 characters with at
least one non-whitespace character, and the judge reads exactly the
bytes written, so the line is written with no trailing line end.

The joke: the phone has watched its owner type "I'm fine", delete
it, and type it again, and the punch lands in the last words, where
a mere phone sees straight through the lie.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

LINE = (
    "You typed 'I'm fine', deleted it, typed it again, "
    "and I'm just a phone, but even I know you're lying."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
