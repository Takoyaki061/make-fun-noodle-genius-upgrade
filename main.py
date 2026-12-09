#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes a single plain-text sentence (max 180 chars) naming the single
best real-world upgrade for a packet of instant noodles to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "The single best upgrade is a jammy soft-boiled egg, cracked into "
    "the steaming broth so its golden yolk melts into a silky, rich "
    "cloud that clings to every strand."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
