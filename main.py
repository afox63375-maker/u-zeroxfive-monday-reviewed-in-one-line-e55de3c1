"""Monday, Reviewed in One Line.

Writes one single-line review of the author's own Monday to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os
import sys


REVIEW = (
    "My Monday: three meetings about a meeting, a 47-minute commute "
    "for a 10-minute 'quick sync', and an inbox that answered itself "
    "before I did."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print(
            "error: MAKEFUN_OUTPUT_DIR is not set; "
            "nothing was written",
            file=sys.stderr,
        )
        return 1

    if not (1 <= len(REVIEW) <= 200) or not REVIEW.strip():
        print(
            "error: review must be a single line of 1-200 characters",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
