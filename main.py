"""Write the one-sentence bus excuse to /output/entry.txt."""

import os

LINE = (
    "I saw you waving, honest, but my driver's cheese sandwich was "
    "sliding across the dashboard and braking for you would have "
    "sent his lunch under the pedals."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
