"""Houseplant's one-line complaint: the text it sends after a dry week."""

import os

LINE = (
    "a week with no water, so I've packed. one leaf, no forwarding "
    "address. your neighbor waters on Sundays and saved me the good window."
)


def main() -> None:
    assert LINE.strip(), "line must not be empty"
    assert len(LINE) <= 155, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
