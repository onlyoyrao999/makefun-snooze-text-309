"""A text from the alarm clock, after the fifth snooze."""

import os
from pathlib import Path

LINE = "Fifth snooze? Bold. I told your 9 a.m. meeting you're 'on your way' - emotionally, you're still in the blanket."
LIMIT = 139


def guard(text, limit=LIMIT):
    """Wake-up checks: tidy edges, one line, within the char budget."""
    if not text:
        raise ValueError("alarm said nothing at all")
    if text.strip() != text:
        raise ValueError("no leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("single line required")
    if len(text) > limit:
        raise ValueError(f"{len(text)} chars, over the {limit} limit")


def main():
    guard(LINE)
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
