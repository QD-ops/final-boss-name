"""Entry for make.fun "Name the Final Boss".

Writes the chosen boss name, exactly as it is, into entry.txt
inside the output directory the grader provides. The name is the
whole entry: nothing is added to it, and no trailing newline is
written, so the file holds exactly the name and nothing else.
"""

import os
import sys

BOSS_NAME = "Kaelvor Ashenmaw"


def write_boss_name_entry() -> int:
    name = BOSS_NAME.strip()
    if not name:
        raise ValueError("boss name must not be empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(name)
    print(name)
    return 0


if __name__ == "__main__":
    sys.exit(write_boss_name_entry())
