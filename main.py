#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke, exactly one sentence, to entry.txt.

Joke (120 chars):
    HR replaced our dead office plant with a laminated poster of a plant
    and a calendar invite titled 'Watering the Poster.'

Output: $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when unset.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import hashlib
import os

JOKE = (
    "HR replaced our dead office plant with a laminated poster of a plant "
    "and a calendar invite titled 'Watering the Poster.'"
)

# sha256 of the joke text (verified: 2 runs byte-identical, see README).
JOKE_SHA256 = hashlib.sha256(JOKE.encode("utf-8")).hexdigest()


def validate(text: str) -> None:
    """Gate: UTF-8, 1-199 chars, single line, single sentence, not blank."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.rstrip("'\"").endswith("."), \
        "entry must be one sentence"


def main() -> None:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
