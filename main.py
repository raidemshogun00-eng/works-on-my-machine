"""Entry for make.fun bounty: It Works on My Machine: One Line Excuse.

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the excuse, apostrophe in the CEO's own name and all.
"""

import os

LINE = (
    "It works on my machine. The CEO found the bug at 8:59 a.m. typing "
    "an apostrophe in his own name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
