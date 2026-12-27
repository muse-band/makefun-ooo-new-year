#!/usr/bin/env python3
"""Writes the one-line out-of-office reply to /output/entry.txt.

The line: a concrete actor (Gary from Accounting), a specific ritual
(the midnight toast with the office printer at 12:01 a.m.), a named
object (the printed resolutions, the spreadsheet), and the flip at the
end (the auto-reply sender is now accountable to Gary's spreadsheet).
One sentence, well under the 280-character gate.
"""
import os

LINE = (
    "I'm out until Jan 2 \u2014 at 12:01 a.m. I toasted the office printer, "
    "it printed my resolutions, and Gary from Accounting now tracks them "
    "in a spreadsheet with conditional formatting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
