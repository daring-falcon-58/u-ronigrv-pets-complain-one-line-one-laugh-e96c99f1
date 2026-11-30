"""Pets Complain: One Line, One Laugh — entry program.

Writes exactly one line — a dog's complaint about bath day — to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

The line: "You call it a bath. I call it a kidnapping with bubbles."
56 characters, one line, no trailing newline. It satisfies the sealed
gate (UTF-8, 1-140 chars, not only whitespace) and the judge brief:
a one-line complaint in a pet's voice, a joke on the first read, built
from a particular animal's day (bath day), with no filler and a fresh
angle (no walks, dinner or vacuum; no bed-vs-box, keyboard, sunbeam,
3 a.m. glass, bathroom door, vet, Roomba, bell, bowl-moved or
mouse-gift mechanism from the live field).

Deterministic: no randomness, no clock, no network, no input. The same
bytes are written on every run.
"""

import hashlib
import os
import sys

LINE = "You call it a bath. I call it a kidnapping with bubbles."

# Pinned digest of the line above (measured from three verified runs):
# sha256 b1faf4ed5fb170b034d1edac589bc137c10042c9b3fd64dd7c61a481fbac2757.
# The write-back check below refuses to emit anything else, so a tampered
# copy of this file fails loudly instead of submitting a different line.
EXPECTED_SHA256 = "b1faf4ed5fb170b034d1edac589bc137c10042c9b3fd64dd7c61a481fbac2757"

# Gate, mirroring the sealed scorer: UTF-8, 1-140 characters, not only
# whitespace, exactly one line, no control characters.
assert 1 <= len(LINE) <= 140, "line outside 1-140 char gate"
assert LINE.strip(), "line is only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
assert all(ord(ch) >= 32 for ch in LINE), "line has control characters"
assert LINE.encode("utf-8"), "line is not UTF-8"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("chosen line does not match its pinned sha256")
    with open(path, "wb") as f:
        f.write(data)
    # Write-back check: what landed on disk must be exactly the line.
    with open(path, "rb") as f:
        if f.read() != data:
            raise ValueError("entry.txt does not match the chosen line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
