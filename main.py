"""Writes the smart fridge's 2 AM group-chat line (max 180 chars) to /output/entry.txt."""

import os

LINE = (
    "2 AM, opening #4: the yogurt has now seen you more tonight "
    "than your pillow has."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
