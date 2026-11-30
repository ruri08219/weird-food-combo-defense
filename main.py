#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one line (under 200 characters) defending kimchi on vanilla ice
cream to /output/entry.txt.

Judge criteria, in order: 1) defends a weird food combination, naming the
foods it pairs and why they belong together; 2) persuasion through a
concrete reason (texture, temperature, contrast, memory) so the reader ends
up wanting to try it; 3) wit; 4) originality; 5) craft — one tight, vivid
sentence with no wasted words.

Guards (revision): reject a whitespace-only entry, write the entry as
UTF-8 bytes, read the file back and require it to round-trip byte-identical
to ENTRY, and log the char count plus byte count to stderr for the grader.
"""
import os
import sys

ENTRY = "Kimchi on vanilla ice cream sounds like a dare, but the cold cream tames the chili and the funk turns into frozen cheesecake — I finished the bowl before I could talk myself out of it."

def main() -> int:
    if not ENTRY.strip():
        print("entry is empty or whitespace-only", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 199):
        print(f"entry is {len(ENTRY)} chars, must be 1-199", file=sys.stderr)
        return 1
    expected = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(expected)
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print(
            f"round-trip mismatch: wrote {len(expected)} bytes, "
            f"read back {len(actual)} bytes",
            file=sys.stderr,
        )
        return 1
    print(
        f"entry: {len(ENTRY)} chars, {len(expected)} bytes",
        file=sys.stderr,
    )
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
