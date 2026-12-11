#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line Yelp-style review, from the dog's point of view,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Stdlib only.
"""

import os
import stat

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 \u2014 Docked one star: he vacuums my sunspot every "
    "Saturday and narrates it like a nature documentary. Still, the warm "
    "laundry pile and the cheese tax keep me renewing my lease."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
