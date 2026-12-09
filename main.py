#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best upgrade sentence to /output/entry.txt.
The sentence must be exactly one sentence, 1-180 characters, plain text.
"""

import os
import re
import sys

ENTRY = (
    "Boil one egg for six and a half minutes, halve it over the noodles, "
    "and let its jammy golden yolk melt into the broth until a 50-cent pack "
    "tastes like a $12 ramen-shop bowl."
)

# A period only ends a sentence when followed by whitespace or end of text,
# so abbreviations and decimals never inflate the count.
_SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def validate(text: str) -> None:
    """Gate: one sentence, 1-180 chars, non-blank, plain UTF-8 text."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > 180:
        raise ValueError(f"entry is {len(text)} chars, over the 180 limit")
    if len(_SENTENCE_END.findall(text)) != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
