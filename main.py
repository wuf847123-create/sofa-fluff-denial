"""I Never Laid a Paw on It.

Entry for the make.fun bounty "Sofa Fluff Denial: Pairwise Image Judge":
a golden retriever sits proudly amid exploded sofa-cushion fluff, one paw
raised in a solemn oath of innocence, the other paw planted squarely on the
torn cushion, with a wisp of stuffing caught in the corner of its mouth.

The program simply copies the bundled 1024x1024 entry.png to the output
directory, byte for byte, so repeated runs produce identical output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    data = SOURCE.read_bytes()
    # PNG signature and the 1 MiB size gate.
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, "entry.png is over 1 MiB"
    # The IHDR chunk follows the signature: length (4), type (4), then the
    # width and height as big-endian 32-bit integers. The gate is exactly
    # 1024 by 1024 pixels, so fail loudly here rather than at grading.
    assert data[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output_dir / "entry.png")
    print(f"Wrote {output_dir / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
