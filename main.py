"""Letter to Your Future Self: One Crypto Lesson.

Writes one letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The letter: 12 May 2022, 3 a.m., watching the UST peg die. The writer
bought more at $0.80 because a discount felt like a rescue. The lesson is
not "avoid stablecoins"; it is a habit: before any deposit, ask what
happens if this breaks, write the answer down, and walk away if nobody
can answer it. The closing echoes the opening hour: the point of the
habit is that the writer gets to sleep.
"""

import os
import sys

LETTER = (
    "Dear future me, remember 12 May 2022, 3 a.m., refreshing the UST peg "
    "while your $6,200 turned into $41, and you bought more at $0.80 "
    "because a discount felt like a rescue? It wasn't. Now, before any "
    "deposit, you ask one question and write the answer down: what happens "
    "if this breaks? If nobody can answer, you walk away, and you sleep."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
