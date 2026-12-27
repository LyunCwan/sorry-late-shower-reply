"""Late reply excuse: perfect shower reply, brain forwarding it to thumbs three hours later."""

import os

TEXT = 'Sorry — I read this, composed a perfect reply in the shower, then spent three hours waiting for my brain to forward it to my thumbs.'
# gate: <=160, believable late-reply excuse, shower-to-thumbs punch last; verified locally 132/160


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
