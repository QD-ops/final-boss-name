"""Write the chosen final-boss name to entry.txt.

Reads MAKEFUN_OUTPUT_DIR (default "/output"), creates it if needed,
and writes exactly "Morvain the Unmade" (no trailing newline) as UTF-8
to entry.txt inside that directory, for the judge to compare.
"""

import os
import sys

NAME = "Morvain the Unmade"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)
    os.chmod(entry_path, 0o644)
    print(NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
