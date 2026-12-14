"""Phone Battery Verdict entry.

Deterministic, standard library only. Writes one line of
25 words or fewer (at most 200 characters), in the voice of
a battery on its last 3%, to /output/entry.txt.
"""

import os

# Revision: one specific detail (productivity videos) carries
# the verdict; no stacked complaints, economy of words kept.
TEXT = (
    "3% left. You ignored my 20% warning for two hours of videos "
    "about productivity, so yes, we're both dying unfulfilled."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
