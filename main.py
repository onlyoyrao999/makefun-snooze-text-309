"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one line (1-139 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output).
"""

import os

LINE = "Fifth snooze? Bold. I told your 9 a.m. meeting you're 'on your way' — emotionally, you're still in the blanket."


def validate(line):
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 139:
        raise ValueError("entry must be 1-139 characters, got %d" % len(line))
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE.strip())
    assert 1 <= len(line) <= 139
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line.rstrip() + "\n")


if __name__ == "__main__":
    main()
