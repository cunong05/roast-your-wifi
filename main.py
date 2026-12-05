#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Deterministic, stdlib-only entry program for the make.fun bounty
u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.

Writes exactly one line (1-180 chars) roasting my own unreliable
Wi-Fi to /output/entry.txt. No network, no randomness, no input.
"""

import sys
from pathlib import Path

# The roast: one line, no mercy. Full bars, zero follow-through --
# the betrayal is the joke, so the comparison has to sting.
ROAST = (
    "My Wi-Fi has five bars and the commitment of a situationship: "
    "full signal, zero follow-through, gone the second I actually need it."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def main() -> int:
    text = ROAST.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars (must be 1-{MAX_CHARS})",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
