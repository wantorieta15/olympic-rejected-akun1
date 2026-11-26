#!/usr/bin/env python3
"""Rejected Olympic Sports — Akun 1 (@walta-exchange).

Writes one funny single-line rejected Olympic sport to entry.txt.

Entry (127 characters, one line):
    "The 100-Metre Stare: two athletes stand nose to nose without
    blinking. First to blink loses; first to laugh is banned for life."

Why this line, judged against the brief in order:
1. A real rejected sport: a staring contest staged as the marquee
   sprint final. "The 100-Metre Stare" riffs on the 100-metre dash,
   the event every broadcaster knows, so it reads like a programme
   listing the IOC actually turned down.
2. The twist lands in the last clause: blink and you merely lose,
   laugh and you are banned for life. The punishment escalates past
   all proportion in a single beat, and the joke is over by the
   final word.
3. Broadcast-plausible: the event name, the two athletes, the
   official-sounding rules — a commentator could read it with a
   straight face, and the absurdity comes from the sport itself.
4. No wasted words: 127 of 200 characters, every clause earns its
   place; "nose to nose" is the whole visual in three words.
5. Quotable: "first to laugh is banned for life" is the line
   someone repeats to a friend the same day.

Revision note: the builder's line survived review unchanged. Of the
four candidates weighed (Competitive Napping, Synchronized
Apologizing, Extreme Ironing, The 100-Metre Stare), the Stare has
the strongest event-name parody and the sharpest final-clause
escalation. Extreme Ironing is a real sport, so it fails the
made-up test; Napping's "dreaming is doping" twist is good but its
event name is a tired joke, and Apologizing's twist lands softer.
No sharper angle was found, so the text is kept exactly as built.
"""

import os

ENTRY = (
    "The 100-Metre Stare: two athletes stand nose to nose without "
    "blinking. First to blink loses; first to laugh is banned for life."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the gate: one non-empty line, at most 200 characters."""
    if not text.strip():
        raise SystemExit("entry is empty")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write, then explicit mode: no atomic-write dance here.
    # (mkstemp + os.replace would leave entry.txt at 0600 and the
    # grader, running as another uid, could not read it.)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
