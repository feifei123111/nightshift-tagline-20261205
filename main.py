#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt.

Nightshift measures real x402 agent payments and publishes its own
corrections, so the tagline promises counting plus public
self-correction in eleven words, two clauses: the count and the
correction. The sealed scorer reads /output/entry.txt (1-100 chars),
so this program writes the sentence to that file, not to stdout.
"""

import os

SUBJECT = "Nightshift counts every x402 agent payment"
PROMISE = "corrects itself in public"
MAX_LEN = 100


def sentence() -> str:
    return f"{SUBJECT} — and {PROMISE}."


def write_entry() -> str:
    text = sentence()
    if not 1 <= len(text) <= MAX_LEN:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{MAX_LEN}")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be one clean line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    path = write_entry()
    # Keep stdout quiet for the harness; the artifact is the file.
    _ = path


if __name__ == "__main__":
    main()
