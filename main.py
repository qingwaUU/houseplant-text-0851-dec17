"""Houseplant's one-line complaint: the text it sends after a dry week.

Voice notes: the plant does not beg, wilt, or threaten. After a week
without water it has quietly made other arrangements, and the text is
a dignified move-out notice. The lowercase, clipped phrasing reads
like a real text message; the concrete details (one packed leaf, no
forwarding address, the neighbor's Sunday watering schedule) carry
the grievance without stating it, and the joke lands on the final
twist -- the neighbor saved it the good window. Guilt through
composure, not complaint.
"""

import os

LINE = (
    "a week with no water, so I've packed. one leaf, no forwarding "
    "address. your neighbor waters on Sundays and saved me the good window."
)


def validate(line: str) -> None:
    """Enforce the entry gate: one non-empty line, at most 155 chars."""
    assert line.strip(), "line must not be empty"
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert len(line) <= 155, f"line too long: {len(line)} chars (gate: 160)"


def main() -> None:
    validate(LINE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
