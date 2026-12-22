"""Night-shift cat cashier: ship the square picture as the entry."""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat-night-shift.png")


def png_size(path: str) -> tuple[int, int]:
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> None:
    # Gate: one whole 1024x1024 PNG, at most 1 MiB.
    assert png_size(SOURCE) == (1024, 1024)
    assert os.path.getsize(SOURCE) <= 1_048_576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
