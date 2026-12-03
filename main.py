#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

Writes exactly one emoji, LOW BATTERY (U+1FAAB), to /output/entry.txt.
No words, no letters, no numbers — just the emoji, no trailing newline.
"""

import os

EMOJI = "\U0001faab"  # 🪫 LOW BATTERY
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

    # Self-check: read back and assert the file holds exactly the one
    # intended character, nothing else.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert len(text) == 1, f"expected 1 character, got {len(text)}"
    assert text == EMOJI, f"expected {EMOJI!r}, got {text!r}"
    print(f"wrote {len(raw)} bytes: {text}")


if __name__ == "__main__":
    main()
