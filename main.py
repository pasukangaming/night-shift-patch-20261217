#!/usr/bin/env python3
"""Entrypoint: copy the pre-drawn mission patch to /output/entry.png.

The artwork (patch.png, 1024x1024) was drawn ahead of time by
draw_patch.py. Nothing is drawn at grade time, so the run needs no
fonts or imaging libraries -- only the standard library.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "patch.png")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    # The grader expects /output/entry.png; fall back to a local
    # output/ folder when /output is not writable (local test runs).
    for target_dir in ("/output", os.path.join(here, "output")):
        try:
            os.makedirs(target_dir, exist_ok=True)
            target = os.path.join(target_dir, "entry.png")
            shutil.copyfile(source, target)
        except OSError:
            continue
        print(f"wrote {target} ({os.path.getsize(target)} bytes)")
        return 0

    print("could not write entry.png anywhere", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
