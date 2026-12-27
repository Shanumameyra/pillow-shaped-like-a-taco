# SPDX-License-Identifier: MIT
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "You fold me in half for 2 a.m. scrolling, drool into the crease, "
    "then act betrayed that I woke up shaped like a taco."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
