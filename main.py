#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture (entry.png, shipped in this repository) to
/output/entry.png. Pure standard library, offline, deterministic.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate cap: 1 MiB


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(src)
    if head != PNG_MAGIC:
        raise SystemExit(f"entry.png is not a PNG (magic {head!r})")
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the {MAX_BYTES}-byte gate cap")
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
