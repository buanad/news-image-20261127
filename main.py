"""Entry program for the make.fun news-image-20261127 bounty.

Copies the entry image (entry.png, shipped in this repository) to the
output directory named by MAKEFUN_OUTPUT_DIR (default "/output") as
entry.png. Standard library only, no network, no clock, no randomness:
the output bytes are always identical to the shipped image.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    source_bytes = source.read_bytes()
    if not source_bytes.startswith(PNG_SIGNATURE):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    source_sha = hashlib.sha256(source_bytes).hexdigest()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    copied = target.read_bytes()
    if len(copied) != len(source_bytes):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    if hashlib.sha256(copied).hexdigest() != source_sha:
        print("SHA-256 mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(copied)} bytes, sha256 {source_sha})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
