#!/usr/bin/env python3
"""Write the robot band entry line to entry.txt."""

import os

# The winning line: picked from three drafts judged pairwise on
# the kit's criteria (a funny robot band name with a few words on
# its hit song first, then a real laugh on the first read, the
# song line adding a second laugh that fits the name, a name you
# would repeat to a friend, and no filler). "The Firmware Five"
# lost because its song joke is a single note; "Sir Vo and the
# Glitches" lost because the name is only a servo pun. Battery
# Low stacks three laughs: the name, the song title, and the
# battery dying at the best part. The gate checks entry.txt as
# UTF-8 text of 1 to 200 characters: this line is 113 code
# points, 114 with its trailing newline (verified by a local
# run, byte for byte against the winning draft).
TEXT = "Battery Low - the robot band whose hit song 'Charge Me Maybe' plays for nine minutes, then dies at the best part."


def write_entry(out_dir: str) -> None:
    """Write the line, with its trailing newline, into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
