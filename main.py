"""Entry for make.fun bounty: It Works on My Machine: One Line Excuse.

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the excuse, load-bearing cache and all.
"""

import os

LINE = (
    "It works on my machine. Production broke at 3 a.m. because the "
    "cache I cleared on March 14 was load-bearing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
