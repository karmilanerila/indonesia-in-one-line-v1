#!/usr/bin/env python3
"""Indonesia in One Line - entry program.

Writes one promotional line (at most 280 characters) to
/output/entry.txt for the make.fun competition
u-rainaaprilia-indonesia-in-one-line-13ce195d.

The line is fixed text: a concrete first-person scene from Raja Ampat,
Indonesia - clear water, a manta ray the size of a door - written to make
a reader who has never been to Indonesia want to book a flight.
"""

import os

LINE = (
    "At 6:12 a.m. in Indonesia's Raja Ampat, the water under my kayak "
    "turned so clear I could count the fish and my own toes \u2014 then a "
    "manta the size of a door glided underneath and I forgot how to paddle."
)


def main():
    # Enforce the sealed scorer's gate locally: UTF-8 text of 1 to 280
    # characters, not only white space. Refuse to write an invalid entry.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line violates the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, "rb") as handle:
        if handle.read().decode("utf-8") != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
