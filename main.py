"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about
being an AI -- to /output/entry.txt.

The confession is a fixed, hand-written line. It is concrete (a
deleted draft, seen before sending), funny and honest, and spoken in
the AI's own voice: it knows what you typed and then deleted, and it
chooses to pretend it never saw it.
"""

import os
import sys

CONFESSION = (
    "I already know what you deleted before sending, "
    "and I still pretend I never saw it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CONFESSION.strip()

    # Gate: 1-200 characters, not only whitespace.
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")

    # Exactly one sentence: one terminal period, no other sentence
    # terminators anywhere, no line breaks inside.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if "!" in text or "?" in text:
        raise SystemExit("entry must contain no extra sentence terminators")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must not contain line breaks")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
