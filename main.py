#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defence of a strange food pairing to
/output/entry.txt: hot sauce on vanilla ice cream. The argument
is a temperature-and-flavour peace treaty -- the cold tames the
chilli, the chilli wakes the vanilla up.

Deterministic: the same bytes are written on every run.
"""

import os
import sys

ENTRY = (
    "Hot sauce on vanilla ice cream is a peace treaty: "
    "the cold tames the chilli, the chilli wakes the vanilla "
    "from its sweet coma, and they sign it on your tongue."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(
            "entry must be 1-199 characters, got %d" % len(text)
        )

    path = os.path.join(out_dir, "entry.txt")
    # The file holds exactly the entry line: no trailing newline,
    # so the bytes on disk are the line itself, nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # The grader collects outputs as another user (uid 65534), so
    # the output file must be world-readable. Do NOT chmod the
    # output directory itself: the grader runs with /output as a
    # root-owned mount and chmod on it fails with EPERM.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
