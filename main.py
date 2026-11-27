#!/usr/bin/env python3
"""Invent a Word We Need -- entry program.

Writes the coined word and its one-line definition to /output/entry.txt.
Standard library only; no network, no secrets, no input files.
"""

import os

ENTRY = (
    'Lastthinger (n.): the colleague who says "one last thing" at 4:58 PM, '
    "then talks until 5:14 while everyone nods at the clock."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Refuse to write anything else.
MAX_CHARS = 140


def check_entry(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")


def main() -> None:
    check_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
