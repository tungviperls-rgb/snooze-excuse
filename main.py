#!/usr/bin/env python3
"""Write the one-line entry for the make.fun snooze excuse bounty.

The entry is a single funny excuse for hitting snooze one more time,
kept under the 120-character gate on one line.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "My 6 a.m. workout plan died at 6:01; I hit snooze to attend "
    "its funeral in my pajamas."
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would reject.
    # Check byte length as well as character length, so a future edit
    # with multi-byte punctuation cannot slip past a byte-counted gate.
    if (
        not ENTRY
        or "\n" in ENTRY
        or len(ENTRY) > 120
        or len(ENTRY.encode("utf-8")) > 120
    ):
        raise ValueError("entry must be one non-empty line of at most 120 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
