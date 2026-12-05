#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry writer.

Writes a four-line original game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-800 characters, at most 120 words, exactly 4 lines
(Name / Hook one sentence / Core loop first 30 seconds / Why replay).
Measured entry: 395 characters, 69 words, 4 lines.
"""

import os
import stat

ENTRY = """Wrong Address
Every address in town is a lie, and you are the only courier who delivers anyway.
Grab a parcel, read its wrong label, sprint to the house it names, and the resident shouts the real address from an upstairs window before your timer runs out.
The street names reshuffle every run, and the residents remember your mistakes — regulars leave traps, shortcuts, and one very patient dog."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    assert len(text.split()) <= 120, f"entry word count {len(text.split())} over 120"
    assert len(text.splitlines()) == 4, f"entry has {len(text.splitlines())} lines, need 4"
    assert text.strip(), "entry is blank"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back verification: the file on disk must be the entry, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == text, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode is not 0644"


if __name__ == "__main__":
    main()
