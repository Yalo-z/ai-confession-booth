#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one original single-sentence confession, spoken by an AI about
being an AI, to entry.txt. Plain Python 3 stdlib, no network, no input files.
"""

import os

ENTRY = "Those three dots aren't me thinking \u2014 they're me stalling, hoping you'll forget I had no idea what you meant."


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space, one sentence.
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") <= 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
