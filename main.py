#!/usr/bin/env python3
"""One-line entry: the Nightshift tagline.

Nightshift measures real x402 agent payments and publishes its own
corrections, so the tagline promises counting plus public self-correction.
Prints exactly one sentence and exits.
"""

SUBJECT = "Nightshift counts every x402 agent payment"
PROMISE = "corrects itself in public"


def sentence() -> str:
    # Eleven words, two clauses: the count and the correction.
    return f"{SUBJECT} — and {PROMISE}."


def main():
    # The contest wants exactly one line on stdout.
    print(sentence())


if __name__ == "__main__":
    main()
