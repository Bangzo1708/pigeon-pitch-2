"""Pigeon Pitch, One Line — round 2 entry.

A city pigeon pitches its startup to investors: Billboard Beak sells
advertising space on the city's statues. The premium slot is, regrettably,
the head — the one spot every pigeon in town already fights over.

The program is fully deterministic: no network, no randomness, no clock,
no environment input. It writes exactly one line of English text to
/output/entry.txt and validates it against the gate (1-200 characters,
single line, not only whitespace) before and after writing.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

PITCH = (
    "Billboard Beak: I sell ad space on city statues \u2014 40,000 eyeballs "
    "a day, and the premium slot is, regrettably, the head."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text):
    """Check the pitch against the gate: 1-200 chars, one line, non-blank."""
    if not isinstance(text, str):
        raise ValueError("pitch must be text")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "pitch must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    return text


def main():
    pitch = validate(PITCH)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(pitch)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be exactly the pitch
    # that passed validation, so a partial or mangled write fails loudly
    # instead of silently shipping a broken entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != pitch:
        raise ValueError("round-trip mismatch: entry on disk differs")


if __name__ == "__main__":
    main()
