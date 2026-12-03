#!/usr/bin/env python3
"""Name the Final Boss entry for make.fun.

Writes the single entry text to entry.txt inside the grader output
directory (MAKEFUN_OUTPUT_DIR, default /output). The output directory
itself is owned by the grader harness and is never chmodded, removed,
or otherwise mutated; only the fresh entry file is created and set to
mode 0644 so a different-uid grader reader can open it.
"""

import os
import sys

ENTRY_TEXT = "Zharogath the World-Ender"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
        fh.flush()
        try:
            os.fsync(fh.fileno())
        except OSError:
            pass
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
