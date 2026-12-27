#!/usr/bin/env python3
"""Make.fun entry: "Your Pillow's Funniest One-Line Complaint About You".

Brief (RULES.txt): one funny sentence, the pillow's complaint about its
owner; entry is the line only, no links/handles/personal details. Judge
criteria in order: (1) pillow's complaint about you, (2) bigger laugh,
(3) grievance only a real pillow could carry, (4) tightest, (5) fresh
phrase. Gate: /output/entry.txt UTF-8, 1-160 characters, not whitespace.

Method: copywriter skill (25 candidates, winners hide in 15-25, clarity
over cleverness, 5-pass edit) + eval-frameworks skill (score sliced by
criterion, weakest slice decides, head-to-head gate). The brief itself
names drool/sweat/punches/floor, so the field is saturated with those;
this line uses a grievance the brief does not name: cool-side flipping.
Full record in CANDIDATES.md.

Draft before the 5-pass edit (155 chars): "At 3 a.m. you flip me over to
get to my cool side and by the morning you have left me warm and dented
on the bed — honestly the worst one-night stand ever."

Second editing pass (copywriter 5-pass edit, passes never combined):
structure — timeline then verdict, verdict stays last; cuts — "flip me
over to get to" becomes "flip me for", "by the morning you have left
me" becomes "leave me ... by seven", "on the bed" and "honestly" cut,
155 to 106 chars; clarity — explicit "You" first so criterion 1 reads
instantly, 3 a.m. and seven are countable times; voice — read aloud,
the em-dash pause is where the verdict lands; power — "worst one-night
stand ever" puts the superlative last and reframes the whole timeline.
Final line, 106 chars, one sentence:

    You flip me for my cool side at 3 a.m. and leave me warm and
    dented by seven — worst one-night stand ever.
"""

import sys
from pathlib import Path

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")

# Owner action, pillow-only detail, physical aftermath, verdict last.
THE_FLIP = "You flip me for my cool side at 3 a.m."
THE_AFTERMATH = "and leave me warm and dented by seven"
THE_VERDICT = "— worst one-night stand ever."

ENTRY = f"{THE_FLIP} {THE_AFTERMATH} {THE_VERDICT}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
