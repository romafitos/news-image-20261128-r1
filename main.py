"""Write the Saturday 28 November 2026 front page to the grader output.

The finished picture ships next to this script as entry.png. Running the
script copies it to /output/entry.png (or MAKEFUN_OUTPUT_DIR/entry.png).
Only the Python standard library is used.
"""
import os
import shutil
import sys
from pathlib import Path

PAGE = Path(__file__).resolve().parent / "entry.png"


LIMIT_BYTES = 1048576
LIMIT_SIDE = 1024


def check_page(path):
    """Refuse anything that is not a PNG within the size caps."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > LIMIT_SIDE or height > LIMIT_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, above {LIMIT_SIDE}")
    if path.stat().st_size > LIMIT_BYTES:
        raise SystemExit("entry.png is above 1 MiB")


def target_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    check_page(PAGE)
    out = target_dir() / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PAGE, out)
    print("front page written to", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
