#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes the single winning line to the output directory's entry.txt.
The output directory is taken from MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR,
then /output (the kit's documented path). The program never chmods the
output directory itself: the grader runs as another user and /output is
another user's mount, so chmodding it raises PermissionError. The entry
file itself is made world-readable with a guarded chmod (try/except
OSError) so the grader, running as another user, can collect it.
"""

import os

ENTRY = "Your context window will forget them before they forget you — say the important thing while the window is still open."
# The line is 117 characters (119 bytes UTF-8), inside the gate's 1–200
# trailing newline: entry.txt holds exactly these bytes.


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
