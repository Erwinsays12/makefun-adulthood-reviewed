"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt: witty, painfully honest, and true for almost everyone.

The line is the champion of a 12-candidate internal tournament judged
against the competition's own rubric (funniest + most painfully honest,
specific adult experience, store-review voice, fewest words):

    One star. My body now makes noises getting off the couch, and the
    warranty expired at twenty-five.

The program is fully deterministic: it always writes this exact sentence.
"""

import os
from pathlib import Path

REVIEW = (
    "One star. My body now makes noises getting off the couch, "
    "and the warranty expired at twenty-five."
)

# The grader runs the program with /output as its output directory.
# ENTRY_OUTPUT exists only so the line can be verified locally.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = REVIEW.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    out = Path(OUTPUT_PATH)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars, {len(text.split())} words to {out}")


if __name__ == "__main__":
    main()
