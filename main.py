#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — entry program.

Writes one line (<=280 chars) to /output/entry.txt.
Python standard library only; deterministic output.
"""

LINE = (
    "I'd spend my last $100 on a full tank of gas, a $12 rotisserie "
    "chicken, and a $7 bunch of flowers for my mum, then drive home "
    "for dinner \u2014 because the last hundred should buy one ordinary "
    "night that feels like before everything got expensive."
)


def main():
    line = LINE
    if not line or not line.strip():
        raise SystemExit("entry line must not be blank")
    if line != line.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(line)}")
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Verify what was written: read it back and confirm it is exactly
    # the validated line plus a trailing newline, still within 280 chars.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise SystemExit("entry.txt content mismatch after write")
    if not 1 <= len(written.strip()) <= 280:
        raise SystemExit("written entry out of 1-280 char range")
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
