"""Sorry I'm Late: the one-line excuse contest: one line.

Push v3 after round2 449/2,953 (v2 dignity scheduling improved from 667), final 19:35 WIB: same dignity joke, compressed to ten-seconds vs three-hours contrast.
"""

import os

TEXT = "Sorry, I typed it in ten seconds, then scheduled my dignity to send it three hours later."
# gate: one line, verified locally 89/160 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
