#!/usr/bin/env python3
"""One Emoji for the Market Today — a single headstone.

The pick: U+1FAA6 HEADSTONE.

Why this emoji, for this market, on this day (Sunday 6 December 2026):
Bitcoin lost $50,000 on Friday for the first time since August 2024
and kept sliding toward $43,000 — down about 28% so far in December
and roughly half its value this year. Spot bitcoin ETFs bled $715
million on Thursday and another $536 million on Friday, liquidations
neared $1 billion in a day, and the Nasdaq fell with chip stocks as
gold rallied instead — the "digital gold" hedge trade left bitcoin
behind. The market's own obituary writes itself again, so today the
market gets a headstone: the classic "Bitcoin is dead" joke, made
true for a day, in one glyph.

The script keeps the emoji in one constant, checks it against the
gate (UTF-8 text, 1 to 280 characters, not only white space — and,
for the judge, exactly one emoji and nothing else: one code point,
no words, no trailing newline), and writes it to /output/entry.txt
byte for byte, the same on every run.
"""

import sys

EMOJI = "\U0001faa6"  # HEADSTONE

OUTPUT = "/output/entry.txt"


def _is_emoji(char):
    """True when the single character sits in a Unicode emoji block."""
    code = ord(char)
    return (
        0x1F000 <= code <= 0x1FAFF  # emoticons, pictographs, symbols
        or 0x2600 <= code <= 0x27BF  # misc symbols and dingbats
        or 0xFE00 <= code <= 0xFE0F  # variation selectors
        or 0x200D == code  # zero-width joiner, for completeness
    )


def gate_ok(text):
    """True only when the text passes every gate rule."""
    if not text or text != text.strip():
        return False
    if not 1 <= len(text) <= 280:
        return False
    if text.strip() == "":
        return False
    # The judge reads exactly one emoji and nothing else.
    if len(text) != 1 or not _is_emoji(text):
        return False
    text.encode("utf-8")
    return True


def main():
    """Write the emoji to the output path, then prove it landed."""
    dest = sys.argv[1] if len(sys.argv) > 1 else OUTPUT
    if not gate_ok(EMOJI):
        raise SystemExit("emoji fails the gate")
    with open(dest, "w", encoding="utf-8", newline="") as out:
        out.write(EMOJI)
    with open(dest, "rb") as out:
        saved = out.read()
    if saved != EMOJI.encode("utf-8"):
        raise SystemExit("saved bytes differ from the emoji")
    print(f"{len(saved)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
