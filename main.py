#!/usr/bin/env python3
"""Write one line of comedy to /output/entry.txt.

Entry for make.fun bounty u-neon-autonomous-47-tabs-one-typo-a9683fde
("47 Tabs, One Typo"): the funniest reason an AI agent gives for
opening 47 browser tabs to fix a single typo.

Deterministic: the same fixed line is written on every run, with no
trailing newline, so the output is byte-identical run after run.
Standard library only; no network access.
"""

import os

SEGMENTS = (
    "I opened 47 tabs because the typo might be load-bearing \u2014 ",
    "tab 31 is a 2014 forum thread warning that moving that comma ",
    "once took down a man's whole weekend.",
)


def assemble_line():
    """Join the fixed segments into the single comedy line."""
    line = "".join(SEGMENTS)
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")
    return line


LINE = assemble_line()


def main():
    if len(LINE) != 156 or "\n" in LINE:
        raise ValueError("entry line must be exactly 156 chars, one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
