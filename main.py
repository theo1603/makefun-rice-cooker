#!/usr/bin/env python3
"""Write the rice cooker's one line to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = (
    "Seven years, 2,555 pots, and you still measure rice with that chipped "
    "coffee mug — tonight, I keep warm for myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
