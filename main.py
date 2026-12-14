#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The Funniest One-Line Late Excuse".

One single-sentence excuse for being late, written to
/output/entry.txt. The joke: waving back at someone who was never
waving at you, then taking the long way round out of pure
embarrassment. No traffic, no alarm clock, no dog — just the
universal shame detour everyone has secretly taken.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving "
    "at me, so I had to take the long way round out of pure embarrassment."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 160  # the bounty gate: UTF-8 text of 1 to 160 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate would reject.

    The gate wants UTF-8 text of 1 to 160 characters, not only
    white space; the brief wants one sentence, so also refuse
    line breaks, padding, and a missing final full stop.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    if not text.endswith("."):
        raise ValueError("entry must read as one finished sentence")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
