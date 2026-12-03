#!/usr/bin/env python3
"""news-image-20261203 v2 — deliver the bundled broadsheet image.

Copies the entry.png that ships beside this file into the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output),
always under the exact name entry.png. Standard library only.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1024 * 1024  # competition cap: entry.png stays at most 1 MiB


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"error: bundled entry.png missing beside main.py: {source}", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        signature = handle.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        print(f"error: {source} does not start with a PNG signature", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size > MAX_IMAGE_BYTES:
        print(f"error: entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    staging = destination + ".part"
    shutil.copyfile(source, staging)
    os.replace(staging, destination)  # atomic: never leave a half-written entry.png
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
