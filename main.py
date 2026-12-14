"""Write one funny line: the alarm clock's excuse for not waking its owner."""

import os

LINE = (
    "I rang at 7:00, you punched snooze like it owed you money, "
    "then threw me in a shoe, so I clocked out and let your boss "
    "do the screaming."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    assert line.strip() == line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
