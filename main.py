"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession (<= 280 characters)
to /output/entry.txt in UTF-8.
"""

import os

ENTRY = "It was me. I drop your calls on purpose — you never once thanked me for the other 23 hours."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 280


def main():
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
