"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt. One line, no trailing newline, well
under the 199-character limit.
"""

import os

LINE = (
    "Restart required to update. Your 40 unsaved tabs, the report due in "
    "an hour, and the brilliant idea you never wrote down will all be "
    "gone. Restart now?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
