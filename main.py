#!/usr/bin/env python3
"""Vibe Check entry for make.fun (slug u-pucuys-vibe-check-d15fe71b).

Writes exactly one line -- the entry -- to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output when the env var is unset. Stdlib only.
"""

import os

ENTRY = (
    "Our codebase gives off 'relay stalls every 35 minutes, "
    "watcher dies unless the boss spawns it, logbook survived "
    "113 VM deaths' energy \u2014 a haunted house with a very "
    "thorough incident report."
)


def main():
    # Input dir is read for interface completeness; this entry needs no input.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
