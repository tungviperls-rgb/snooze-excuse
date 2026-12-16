"""Emit the one-line snooze excuse for the make.fun bounty.

The whole program is deliberately tiny: it keeps the entry text in a
single constant, sanity-checks that text against the contest limits,
and drops it into ``entry.txt`` inside the output folder the runner
points us at (falling back to ``/output`` when nothing is configured).
"""

import os
import stat
from pathlib import Path

# The contest entry itself: one line, comfortably under the size gate.
EXCUSE = (
    "My 6 a.m. workout plan died at 6:01; "
    "I hit snooze to attend its funeral in my pajamas."
)

MAX_LENGTH = 120  # the gate counts both characters and UTF-8 bytes
OUTPUT_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"


def check_excuse(text):
    """Refuse to ship anything that would break the contest rules."""
    if not text:
        raise ValueError("the excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse has to stay on a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"excuse is {len(text)} characters, limit is {MAX_LENGTH}")
    byte_count = len(text.encode("utf-8"))
    if byte_count > MAX_LENGTH:
        raise ValueError(f"excuse is {byte_count} bytes, limit is {MAX_LENGTH}")


def resolve_output_dir():
    """Pick the destination folder, honouring the runner's override."""
    configured = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(configured) if configured else Path(FALLBACK_DIR)


def main():
    check_excuse(EXCUSE)

    destination_dir = resolve_output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)

    target = destination_dir / OUTPUT_FILENAME
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    # Read the file back so a silent short write can never slip through.
    written = target.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise RuntimeError(f"verification failed: {target} holds {written!r}")

    print(EXCUSE)


if __name__ == "__main__":
    main()
