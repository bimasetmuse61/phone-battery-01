"""Phone Battery Verdict entry. Deterministic, standard library only.
Writes the entry text (at most 200 characters) to /output/entry.txt.
"""
import os
TEXT = "3% left. You ignored my 20% warning for two hours of videos about productivity, so yes, we're both dying unfulfilled."
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
if __name__ == "__main__":
    main()
