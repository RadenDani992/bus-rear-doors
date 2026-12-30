"""Write the one-sentence bus excuse to /output/entry.txt."""

import os

LINE = (
    "I saw you waving and kept rolling—last Tuesday you dropped a "
    "coat button in my fare box instead of a coin, so today you got "
    "a lovely view of my rear doors."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    # Judge components: bus saw the wave and kept rolling, one concrete
    # detail (coat button in the fare box), punchline on the final words.
    for token in ("waving", "kept rolling", "coat button", "fare box"):
        assert token in LINE, token
    assert LINE.endswith("rear doors.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
