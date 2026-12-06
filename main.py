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
EXPECTED_CODEPOINT = 0x1FAA6
EXPECTED_UTF8 = b"\xf0\x9f\xaa\xa6"  # the exact bytes HEADSTONE encodes to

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


def _is_pinned_emoji(text):
    """True only when the text is exactly the chosen headstone.

    The entry is pinned to one code point, not to any emoji: the judge
    reads a single glyph, so a different emoji would be a different
    entry. The UTF-8 bytes are checked too, so no encoding surprise
    can swap the glyph under us.
    """
    return (
        isinstance(text, str)
        and len(text) == 1
        and ord(text) == EXPECTED_CODEPOINT
        and text.encode("utf-8") == EXPECTED_UTF8
    )


def gate_ok(text):
    """True only when the text passes every gate rule.

    Gate, in order: a non-empty string with no leading or trailing
    whitespace, within the 1-to-280-character window, and exactly the
    pinned headstone emoji — one code point, no words, no trailing
    newline. The old dead branch (a strip-equality check that could
    never fire after the whitespace check above it) is gone.
    """
    if not isinstance(text, str) or not text:
        return False
    if text != text.strip():
        return False
    if not 1 <= len(text) <= 280:
        return False
    # The judge reads exactly one emoji and nothing else.
    if not _is_emoji(text[0]) or not _is_pinned_emoji(text):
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
    if saved != EXPECTED_UTF8:
        raise SystemExit("saved bytes differ from the pinned emoji")
    print(f"{len(saved)} bytes -> {dest} (U+{EXPECTED_CODEPOINT:04X})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
