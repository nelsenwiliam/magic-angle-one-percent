#!/usr/bin/env python3
"""Write one funny line about a phone dying at 1% battery.

Pure standard library. The line is chosen for a single clean turn:
the familiar ritual of holding a frayed charger cable at the one
angle where it still works, pleading with the phone, then the flat
reminder that electricity was all it ever needed.
"""

import os
from pathlib import Path

LINE = (
    "At 1%, I held the frayed charger cable at the one magic angle, "
    "whispering 'stay with me' to a phone that only needed electricity."
)


def output_path() -> Path:
    """Where the harness expects entry.txt, with local fallbacks."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in LINE, "the entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, gate is 1-140"
    assert LINE.strip(), "the entry must not be only white space"

    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local run without a writable /output: keep the entry beside us.
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)


if __name__ == "__main__":
    main()
