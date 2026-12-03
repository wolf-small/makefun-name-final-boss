#!/usr/bin/env python3
"""Writes one original final-boss name to /output/entry.txt."""

import os

BOSS_NAME = "Zharogath the World-Ender"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
