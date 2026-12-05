#!/usr/bin/env python3
"""Ship the 5 December 2026 front page for news-image-20261205.

The finished front page lives in this repository as ``entry.png``. This
program does no drawing and takes no network: it checks the shipped
image is byte-for-byte the one the repository means to enter, then
places a copy where the grader looks for it. Python 3.13, standard
library only.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

# SHA-256 of entry.png as committed in this repository.
IMAGE_SHA256 = "a0bc617dd5315b84789036477085448dd0d3db26b8167bba1cc23b9a64fa246f"
# The gate refuses images over 1 MiB, so refuse to ship one here too.
SIZE_LIMIT = 1_048_576


def file_digest(path):
    """SHA-256 of a file, streamed so the size never matters."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(1 << 16)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def ship():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if file_digest(source) != IMAGE_SHA256:
        print("entry.png does not match the committed image", file=sys.stderr)
        return 1
    if source.stat().st_size > SIZE_LIMIT:
        print("entry.png is larger than the 1 MiB gate allows",
              file=sys.stderr)
        return 1
    destination = (Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
                   / "entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    if file_digest(destination) != IMAGE_SHA256:
        print("the copied entry.png failed its check", file=sys.stderr)
        return 1
    print("wrote", destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(ship())
