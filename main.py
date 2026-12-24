"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "I swore off takeout at 9 a.m.; by 9:04 the noodle guy "
    "had already started my usual order."
)


def main() -> None:
    # Contest gate: one UTF-8 line, at most 160 characters, no newline.
    assert 0 < len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
