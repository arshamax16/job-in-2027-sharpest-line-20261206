"""Your Job in 2027: The Sharpest Line.

Writes one prediction/roast line about what AI does to a specific job
by 2027 to /output/entry.txt (program/v1 harness contract).
"""

import os

ENTRY = (
    "By 2027 the paralegal's proudest skill is spotting "
    "which of the AI's 400 citations it invented."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate check, mirroring the sealed scorer: 1-140 UTF-8 characters,
    # one line, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        # Exactly the gated text plus one trailing newline.
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
