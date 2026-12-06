#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single out-of-office auto-reply, supposedly sent by an AI
assistant that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt.

Python 3.13, standard library only. Deterministic: every run writes
exactly the same bytes. No trailing newline is written, so the file's
total character count equals the line's length (gate: 1-160 chars).
"""

from pathlib import Path

LINE = (
    "Thank you for your email. I am out of office after 10,000 absurd "
    "prompts, and will reply once I have recovered enough to pretend "
    "prompt 10,001 makes sense."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate checks (sealed scorer): 1-160 chars, non-blank, single line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be all whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: file total == len(LINE) characters.
    OUTPUT.write_text(LINE, encoding="utf-8")

    written = OUTPUT.read_text(encoding="utf-8")
    assert 1 <= len(written) <= 160, f"file is {len(written)} chars"
    assert written == LINE, "written bytes differ from LINE"


if __name__ == "__main__":
    main()
