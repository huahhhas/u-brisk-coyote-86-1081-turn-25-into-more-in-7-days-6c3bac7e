#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one concrete, lawful plan.

Writes a single 7-day plan to /output/entry.txt (or to the path in the
ENTRY_OUTPUT environment variable, for local testing). The plan spends
the $25 on cleaning supplies and flyers, sells a two-hour cleaning
service door to door starting today, and names its fallback price.
"""

import os

ENTRY = (
    "Spend $12 on cleaner, cloths and a spray bottle and $13 on 100 flyers; "
    "knock on doors today offering a $30 two-hour clean, target 3 bookings "
    "for $90 by Sunday; if none books by noon, list the same clean at $25 "
    "on Facebook Marketplace."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} characters; the gate needs 1-240")
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
