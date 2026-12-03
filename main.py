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
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
