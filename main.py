"""Name the Final Boss entry for make.fun.

Writes one original final-boss name to /output/entry.txt. The bounty
gate requires UTF-8 text of 1 to 60 characters; the judge wants a
name of one to three words and nothing else.
"""

import os

NAME = "The Last Hunger"


def main() -> None:
    name = NAME.strip()
    assert 1 <= len(name) <= 60, "name must be 1-60 characters"
    assert 1 <= len(name.split()) <= 3, "name must be one to three words"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the file LF-only on every platform.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(name)


if __name__ == "__main__":
    main()
