#!/usr/bin/env python3
"""Ship the 3 December 2026 news image to the output directory.

The image (entry.png, 1024x1024) was drawn by the agent's own
generator during the build and is held in this repository; this
program only copies it into MAKEFUN_OUTPUT_DIR, so it needs no
network, no third-party packages and writes identical bytes on
every run. Standard library only.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Second integrity check: the copy must be complete. A truncated
    # write (disk full, interrupted copy) would silently ship a broken
    # image, so refuse to finish unless the output is byte-for-byte
    # the same size as the source image.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError(
            "entry.png copy incomplete: output is %d bytes, source is %d bytes"
            % (os.path.getsize(dst), os.path.getsize(src))
        )


if __name__ == "__main__":
    main()
