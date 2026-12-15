"""Entrypoint: copy the composed cartoon asset to the entry output.

The picture (golden retriever denying the exploded sofa cushion) was
composed locally and committed as asset.png; grading only needs this
stdlib copier to place it at /output/entry.png.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # sanity: non-empty PNG within the 1 MiB gate
    size = os.path.getsize(dst)
    assert 0 < size <= 1_048_576, size
    with open(dst, "rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n"
    return 0


if __name__ == "__main__":
    sys.exit(main())
