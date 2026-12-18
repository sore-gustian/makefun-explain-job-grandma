"""Soup in January, With Charts: a data analyst explained for grandma."""

import os

LINE = (
    "I'm a data analyst: I sort piles of grocery receipts so my boss can "
    "announce, with charts, that people buy soup in January."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
