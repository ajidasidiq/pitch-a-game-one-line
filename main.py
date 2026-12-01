#!/usr/bin/env python3
"""Write one game pitch line to /output/entry.txt.

The entry is a single-line pitch for an original game idea, 140
characters at most, written for the judge's brief: name the game, show
its hook, and make a publisher want to play it on first read.

The game: PATCH DAY. You are the only developer awake when your MMO
launches, hotfixing live exploits while a million players race to
break your game before breakfast. The twist flips the usual power
fantasy: instead of playing the hero inside the game, you play the
person keeping the game itself alive, and the enemies are your own
players, armed with every exploit they can find. One concrete moment
of play — the launch-morning scramble — carries the whole pitch.
"""

import os
import sys

MESSAGE = (
    "PATCH DAY: the only dev awake at your MMO's launch, hotfixing "
    "exploits while a million players race to break your game before "
    "breakfast."
)

MAX_CHARS = 140


def main() -> int:
    text = MESSAGE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    if len(text.splitlines()) != 1:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if ":" not in text:
        # The judge's first criterion is that the line names the game
        # and its hook: "PATCH DAY:" names the game, the rest is the hook.
        print("entry must name the game before its hook", file=sys.stderr)
        return 1
    if MESSAGE != MESSAGE.strip():
        print("entry must not have leading or trailing whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
