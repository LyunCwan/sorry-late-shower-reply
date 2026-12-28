"""Push v2 after 667/1,981: shower-thumbs was cute but convoluted; too-eager dignity scheduling is instantly relatable."""

import os

TEXT = 'Sorry — I typed the reply, read it back, decided it sounded too eager, and scheduled my dignity for three hours later.'
# gate: one line, verified locally 118/160 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
