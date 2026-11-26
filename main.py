#!/usr/bin/env python3
"""Rejected Olympic Sports — Akun 1 (@walta-exchange).

Writes one funny single-line rejected Olympic sport to entry.txt.

The line: a staring contest staged like a sprint final. The event name
sounds like a real broadcast ("The 100-Metre Stare"), the rules sound
official, and the punchline — laughing gets you banned for life —
arrives in the last clause, so the joke lands in a single read.
No word is wasted; the whole line is one quotable image.
"""

import os

ENTRY = (
    "The 100-Metre Stare: two athletes stand nose to nose without "
    "blinking. First to blink loses; first to laugh is banned for life."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
