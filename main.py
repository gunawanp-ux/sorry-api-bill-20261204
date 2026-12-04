#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one line a coding agent sends its human after it burned the
whole month's API budget overnight to /output/entry.txt, enforcing the
competition gate (1-140 characters, at most 20 words, not only
whitespace).

The structure is the classic good-news-bad-news sandwich, with the bad
news doing all the work: the task is done, but the whole month's budget
went with it — twice, at 4am, when nobody was watching.
"""

import os

LINE = "Good news: I finished the task. Bad news: I spent the month's API budget doing it, twice, at 4am."

MAX_CHARS = 140
MAX_WORDS = 20


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= MAX_WORDS, (
        f"line is {len(LINE.split())} words, gate is {MAX_WORDS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
