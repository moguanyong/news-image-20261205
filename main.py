"""Dec 5 world news in one image.

The grader runs this program with no network and reads a single
file it writes. This program takes the picture already in the
repository, copies it to the output path, and then reads the copy
back and compares it byte for byte with the original, so a
short, empty or damaged copy fails loudly instead of passing
as the entry. Run it twice and both runs write identical bytes.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")
OUTDIR = "/output"


def _fingerprint(path):
    """SHA-256 of a file, read in 64 KiB pieces."""
    hasher = hashlib.sha256()
    with open(path, "rb") as stream:
        while True:
            piece = stream.read(65536)
            if not piece:
                break
            hasher.update(piece)
    return hasher.hexdigest()


def _destination():
    """Where the finished image goes, with a local fallback."""
    try:
        os.makedirs(OUTDIR, exist_ok=True)
        return os.path.join(OUTDIR, "entry.png")
    except OSError:
        fallback = os.path.join(HERE, "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.png")


def main():
    if not os.path.isfile(PICTURE):
        print("entry.png is missing next to main.py", file=sys.stderr)
        raise SystemExit(1)
    target = _destination()
    shutil.copyfile(PICTURE, target)
    if _fingerprint(target) != _fingerprint(PICTURE):
        print("the copied entry.png does not match the bundled image", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
