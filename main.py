"""Write the one-sentence bus excuse to /output/entry.txt."""

import os

LINE = (
    "I saw you waving and kept rolling—my destination blind had "
    "already flipped to 'Depot', and I never argue with anything "
    "written on my own forehead."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    # Judge components: bus saw the wave and kept rolling, one concrete
    # detail (destination blind flipped to Depot), punchline last word.
    for token in ("waving", "kept rolling", "destination blind", "Depot"):
        assert token in LINE, token
    assert LINE.endswith("forehead.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
