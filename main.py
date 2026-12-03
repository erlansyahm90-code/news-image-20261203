#!/usr/bin/env python3
"""Deliver the finished front page to the grader's output folder.

build_image.py draws entry.png (Thursday 3 December 2026) and the PNG is
committed beside this file. The grader runs offline and installs
nothing, so this program's whole job is a faithful copy with two sanity
checks first: the payload must really be a PNG, and it must fit the
1 MiB cap. The bytes land in entry.png under the output directory
($MAKEFUN_OUTPUT_DIR, default /output), so two runs write identical
output.
"""

import hashlib
import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1_048_576


def deliver() -> Path:
    source = Path(__file__).resolve().parent / "entry.png"
    payload = source.read_bytes()
    if not payload.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{source} does not start with a PNG signature")
    if len(payload) > BYTE_CAP:
        raise SystemExit(f"{source} is {len(payload)} bytes, over the cap")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(f"entry.png: {len(payload)} bytes, sha256 {digest} -> {target}")
    return target


if __name__ == "__main__":
    deliver()
