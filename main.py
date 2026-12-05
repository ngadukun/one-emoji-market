#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Design (written from scratch): the market today, Sunday 6 December 2026,
is a crab. Traditional markets are closed for the weekend, and crypto just
ate a record liquidation flush — a ~15% ETH wipeout in a day — so nobody is
trending anywhere: sellers are exhausted, buyers are waiting, and price is
shuffling sideways in a narrow band. The crab is the market's own meme for
exactly that: not up, not down, just sideways, claws out. One emoji, no
words, and the crab says all of it.

The program writes entry.txt holding exactly that one emoji.
"""

import os

# The pick: crab market — sideways chop after the flush, weekend drift.
EMOJI = "\U0001f980"  # 🦀

OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    """Where the grader wants the deliverable.

    MAKEFUN_OUTPUT_DIR in the grading sandbox; the script's own directory
    as a fallback so `python3 main.py` works by hand too.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    target = os.path.join(output_dir(), OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EMOJI + "\n")
    os.chmod(target, 0o644)
    # Self-check: the deliverable must be exactly one line holding exactly
    # one emoji — no words, no extra lines, no stray whitespace.
    with open(target, "r", encoding="utf-8") as handle:
        text = handle.read()
    assert text == EMOJI + "\n", "entry.txt must hold one emoji and a newline"
    assert text.strip() == EMOJI, "entry.txt must hold a single emoji"


if __name__ == "__main__":
    main()
