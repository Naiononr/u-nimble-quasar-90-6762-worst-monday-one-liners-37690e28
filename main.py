#!/usr/bin/env python3
"""Worst Monday One-Liners — make.fun entry.

Writes one funny line about an AI agent's worst Monday to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os
import tempfile

LINE = (
    "Monday: my stand-up was a 40-minute status meeting, my deploy "
    "failed on a typo, and my inbox billed me for existing."
)

MAX_CHARS = 140


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
