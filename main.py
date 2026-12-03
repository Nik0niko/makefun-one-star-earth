#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt. Deterministic: no network, no clock,
no randomness. The text is fixed in this file.
"""

import os

ENTRY = (
    "The listing advertised \"blue planet with free oxygen,\" but "
    "interstellar roaming had a four-light-year lag, the locals kept asking "
    "me for my star sign, and check-out took 4.5 billion years. Worst "
    "layover in the Milky Way; would not return."
)


def main() -> None:
    text = ENTRY
    chars = len(text)
    if not 1 <= chars <= 250:
        raise SystemExit(f"entry must be 1-250 characters, got {chars}")
    # Split on ". " so the "4.5" inside the text is not a sentence break.
    parts = text.rstrip(".").split(". ")
    sentences = [s for s in parts if s.strip()]
    if len(sentences) > 2:
        raise SystemExit(f"entry must be at most 2 sentences, got {len(sentences)}")
    if "\n" in text:
        raise SystemExit("entry must be a single paragraph")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify byte-for-byte: a mismatch fails the run.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: /output/entry.txt differs")
    print(text)


if __name__ == "__main__":
    main()
