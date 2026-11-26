#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun one-liner entry.

Writes a single funny diagnosis, in an AI therapist's calm clinical
voice, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when run
locally). Python 3, standard library only, no network, no secrets.
"""

import os
import sys

# The entry: one line, an AI therapist's diagnosis, deadpan clinical
# voice with the laugh landing on the last word.
ENTRY = (
    "Diagnosis: you have been buffering since 2019. "
    "Treatment: one full restart, outdoors, with a sandwich."
)


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > 200:
        print("entry must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
