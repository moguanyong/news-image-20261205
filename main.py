"""make.fun bounty: Sum up 5 December's world news in one image.

No network, fully deterministic: writes the bundled entry.png
to /output/entry.png. Running it twice produces identical bytes.
After copying, the output is verified byte-for-byte against the
bundled image, so a truncated or failed copy is never silently
accepted as the entry.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png missing next to main.py", file=sys.stderr)
        raise SystemExit(1)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
    except OSError:
        out_dir = os.path.join(HERE, "output")
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    if _sha256(target) != _sha256(SOURCE):
        print("copied entry.png does not match the bundled image", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
