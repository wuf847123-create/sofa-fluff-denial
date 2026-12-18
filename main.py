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
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output_dir / "entry.png")
    print(f"Wrote {output_dir / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
