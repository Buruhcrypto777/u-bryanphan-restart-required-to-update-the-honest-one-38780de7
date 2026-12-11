#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Entry program for the make.fun bounty
``u-bryanphan-restart-required-to-update-the-honest-one-38780de7``.

The brief asks for a single plain-text line, at most 199 characters: the
brutally honest version of the familiar "Restart Required to Install
Updates" popup, arriving at the worst possible moment -- mid-work, with
40 unsaved tabs open.  Entries are compared pairwise by an AI judge on
wit, comedic timing, and painful realism, with extra credit for vivid,
concrete detail over generic complaint.

How this program works
----------------------
There is deliberately almost nothing to it, because the artifact being
judged is one line of text:

1. The popup line lives in the ``LINE`` constant below, written for this
   bounty.  Its jokes are stacked in the order a real popup would hurt:
   first the surveillance-honest admission that the machine *saw* the
   unsaved work (40 tabs, an unsent "per my last email," -- the email
   nobody sends calmly -- and the first flow state all week), then the
   timing confession that all of that is precisely why the restart is
   happening now, and finally the two fake choices every update dialog
   offers, renamed to what they actually mean.
2. ``main()`` resolves the output directory from the ``OUTPUT_DIR``
   environment variable, defaulting to ``/output`` -- the directory the
   sealed scorer reads.
3. It creates that directory if needed and writes the line, followed by
   exactly one trailing newline, to ``entry.txt`` inside it, encoded as
   UTF-8.

Writing the file (rather than printing to stdout) is the whole point:
the gate scorer checks ``/output/entry.txt`` for UTF-8 text of 1 to 199
characters that is not only whitespace, and only a valid file reaches
the judge.  A program that merely prints its line scores Valid 0.

Only the Python standard library is used, the output is deterministic,
and running the program any number of times produces a byte-identical
``entry.txt``.
"""

import os
from pathlib import Path

# The final popup line (193 characters).  The revision from the first
# draft added the popup's own voice -- "yes, we saw" -- so the machine
# admits it watched the unsaved work pile up, and renamed the snooze
# button to what clicking it really is: lying to yourself for 10 minutes
# before the same restart takes the same tabs anyway.
LINE = (
    "Restart required to install updates: yes, we saw your 40 unsaved "
    "tabs, unsent 'per my last email,' and first flow state all week "
    "\u2014 that's why now. [Lose it now] [Lie to yourself for 10 minutes]"
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Return ``line`` if it passes the gate, else raise ``ValueError``.

    The sealed scorer accepts UTF-8 text of 1 to 199 characters that is
    not only whitespace; this entry additionally promises a single line,
    so an embedded newline is rejected here rather than shipped.  The
    trailing newline added at write time is counted too, keeping the
    whole file inside the 199-character cap either way it is measured.
    """
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) + 1 > MAX_CHARS:  # +1 for the trailing newline
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"with its trailing newline it must fit in {MAX_CHARS}"
        )
    return line


def main() -> None:
    """Write the one-line popup to ``$OUTPUT_DIR/entry.txt``."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (validate(LINE) + "\n").encode("utf-8")
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
