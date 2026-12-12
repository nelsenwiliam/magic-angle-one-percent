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


def candidate_paths() -> list[Path]:
    """Where entry.txt may belong, best first.

    The graded run names its output directory in MAKEFUN_OUTPUT_DIR
    (grade-local --driver process) or mounts /output (the server).
    A plain local run may have neither writable, so the current
    directory is the last resort rather than a crash.
    """
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("entry.txt"))
    return paths


def write_entry() -> Path:
    """Write the line to the first candidate that accepts it."""
    last_error: OSError | None = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError as error:  # unwritable mount or directory
            last_error = error
    raise OSError("no writable place for entry.txt") from last_error


def main() -> None:
    assert "\n" not in LINE, "the entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, gate is 1-140"
    assert LINE.strip(), "the entry must not be only white space"

    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
