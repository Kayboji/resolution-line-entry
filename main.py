"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "I resolved to read more this year, so I read the pizza menu "
    "twice before ordering."
)


def main() -> None:
    assert 0 < len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
