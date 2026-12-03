#!/usr/bin/env python3
"""Write the prepared entry image to the output directory (stdlib only)."""

import os
import struct
import sys
import tempfile
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def load_checked_image(path):
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path.name}: {len(data)} bytes exceeds the 1 MiB cap")
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        raise ValueError(f"{path.name}: not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError(f"{path.name}: PNG header chunk missing")
    width, height = struct.unpack(">II", data[16:24])
    if not (1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE):
        raise ValueError(f"{path.name}: {width}x{height} is outside the size limits")
    return data


def write_atomically(dest_dir, data):
    dest_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=dest_dir, prefix=".entry-", suffix=".part")
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, dest_dir / "entry.png")
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        payload = load_checked_image(here / "assets" / "entry.png")
        write_atomically(out_dir, payload)
    except (OSError, ValueError) as exc:
        print(f"main.py: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
