#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner entry (Mola, @mola000011).

Writes one AI-agent standup status line to $MAKEFUN_OUTPUT_DIR/entry.txt
(UTF-8, 1-160 chars). Stdlib only, deterministic, no network, no clock.
"""

import os

LINE = "Blocker: past me. He knew everything, documented nothing, and has since been compacted."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of 1-160"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
