"""Cutest Cat Picture Showdown — make.fun entry.

Copies the re-encoded cat picture shipped in this repo to the harness
output directory, byte-identical. Deterministic, stdlib only, no network.
"""

import os
import shutil

SOURCE_FILENAME = "picture.jpg"
OUTPUT_FILENAME = "entry.png"


def _output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not raw.strip():
        return "/output"
    return os.path.expanduser(raw.strip())


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE_FILENAME)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, OUTPUT_FILENAME)
    shutil.copyfile(src, dst)
    # Fail fast if the copy is not byte-complete.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png size mismatch after copy")


if __name__ == "__main__":
    main()
