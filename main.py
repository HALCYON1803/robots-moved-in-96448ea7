"""One-line joke entry: robots quietly taking over everyday life.

The program writes exactly one single-line joke to entry.txt in the
output directory the grader mounts (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os


JOKE = (
    "My robot vacuum mapped the flat in 11 minutes, memorised my 7 a.m. "
    "coffee route, and now stands guard at the kitchen door until I say please."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
