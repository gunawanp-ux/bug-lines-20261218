"""Write the self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Bug: Undo has undone my entire morning one press at a time, "
    "and I need it fixed before I press it again"
)
MAX_CHARS = 200


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
