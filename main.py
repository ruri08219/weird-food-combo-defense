#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one line (under 200 characters) defending kimchi on vanilla ice
cream to /output/entry.txt.

Judge criteria, in order: 1) defends a weird food combination, naming the
foods it pairs and why they belong together; 2) persuasion through a
concrete reason (texture, temperature, contrast, memory) so the reader ends
up wanting to try it; 3) wit; 4) originality; 5) craft — one tight, vivid
sentence with no wasted words.
"""
import os
import sys

ENTRY = ("Kimchi on vanilla ice cream sounds like a dare, but the cold cream "
         "tames the chili and the funk turns into frozen cheesecake — "
         "I finished the bowl before I could talk myself out of it.")

def main() -> int:
    if not (1 <= len(ENTRY) <= 199):
        print(f"entry is {len(ENTRY)} chars, must be 1-199", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
