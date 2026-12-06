#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction/roast about what AI does to a
specific job by 2027 to /output/entry.txt.

The line targets the cashier: self-checkout machines already need a
human called over to clear their errors, so the twist lands on a detail
only someone who has worked (or watched) a checkout lane would know --
the machine accuses the very person whose job it took, and she still
has to come and clear it herself. One sentence, one beat, no setup.
"""

import os

ENTRY = (
    "By 2027 the self-checkout will accuse the cashier of stealing, "
    "and she'll still be the one called over to clear it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
