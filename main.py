"""Best AI Shorts Formula entry.

Writes the winning formula (278 chars) to /output/entry.txt using an
atomic write: temp file in the same directory, then os.replace, chmod 644.
Stdlib only, fully deterministic.
"""

import os
import stat

ENTRY = (
    "HOOK 0-2s: alarm 06:00, 'My AI made money while I slept.' "
    "Loop: how much? CAPS: word-by-word, bold white 72pt, yellow $, "
    "lower-third. BEATS: 2-10 02:00/03:30/05:00, 10-20 glitch, 20-28 "
    "balance, 28-30 'Again tomorrow?' TOOLS: GPT-4o, ElevenLabs, "
    "CapCut, 9:16. SERIES: same alarm."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Gate: the entry must be 1-280 chars of UTF-8 text, not only whitespace.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
