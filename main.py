#!/usr/bin/env python3
"""Entry for make.fun bounty 'Sum up 4 December's world news in one image'.

Writes one image to /output/entry.png.

The image (entry.png, shipped in this repository) was generated
deterministically by generate_image.py from the verified Dec 4 2026 news
stories listed in NEWS.md, using only Pillow and system fonts, with no
network access. This program itself uses only the Python standard library:
it copies the shipped image to /output/entry.png, so two runs write
byte-identical output.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({DST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
