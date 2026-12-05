#!/usr/bin/env python3
"""Entrypoint for the 4 December 2026 world-news poster.

Copies entry.png (shipped alongside this file) into the output
directory given by MAKEFUN_OUTPUT_DIR (default "out"), creating the
directory if needed, and verifies the copy byte-for-byte by size.
Standard library only; no network, no randomness, no timestamps.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("missing source file: %s" % SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    src_hash = _sha256(SOURCE)
    dst_hash = _sha256(dest)
    if src_hash != dst_hash:
        raise SystemExit("copy failed: sha256 mismatch for %s" % dest)
    print("copied entry.png (%d bytes, sha256 %s) to %s"
          % (os.path.getsize(dest), dst_hash, dest))


if __name__ == "__main__":
    main()
