"""Copy the bundled front page to the grader output.

The entry image sits beside this file as entry.png. This program writes it
to /output/entry.png, or to MAKEFUN_OUTPUT_DIR/entry.png for a local run.
Standard library only: no network, no randomness, fully deterministic.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    src = HERE / "entry.png"
    with open(src, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024 cap")
    dst = OUT / "entry.png"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    size = dst.stat().st_size
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
