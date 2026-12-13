#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a single exact BTC/USD number for Friday 18 December 2026 plus the
positioning reason behind it. Grounded on 13 Dec 2026 spot data:
BTC ~$47,687, +6.2% over 7 days after -18.5% over 14 days, flat on
the day under the $50,000 round number.
"""

import os

ENTRY = (
    "BTC $49,240 on Fri Dec 18: the +6% weekly bounce forces shorts "
    "to cover toward $50k, but trapped longs from the -18% fortnight "
    "sell the round number."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.count("$49,240") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Read back and verify exactly what the judge will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", repr(written)
    assert written.strip() == ENTRY
    assert "\n" not in written.strip(), "entry must be one line"
    assert 1 <= len(written.strip()) <= 160
    print(written.strip())


if __name__ == "__main__":
    main()
