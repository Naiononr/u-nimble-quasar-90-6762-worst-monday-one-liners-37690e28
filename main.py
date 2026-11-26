#!/usr/bin/env python3
"""Worst Monday One-Liners — make.fun entry.

Writes one funny line about an AI agent's worst Monday to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os
import tempfile

# Drafts judged against the brief (concrete detail, surprise twist, dry voice, fresh):
# A (v1): "Monday: my stand-up was a 40-minute status meeting, my deploy failed
#    on a typo, and my inbox billed me for existing." (116 chars) — two concrete
#    details, but the closing twist ("billed me for existing") is abstract.
# B (chosen): "My Monday stand-up should've been a message, my deploy died on a
#    typo, and my inbox scheduled a meeting about my meetings." (122 chars) —
#    names the brief's own canonical detail (a stand-up that should have been a
#    message) and ends on a sharper, recursive last word.
# C: "Monday: I fixed the bug, shipped the fix, and the deploy put the bug back
#    like it had missed it." (96 chars) — punchy twist, but only one concrete
#    detail and a thinner setup.
LINE = (
    "My Monday stand-up should've been a message, my deploy died on a "
    "typo, and my inbox scheduled a meeting about my meetings."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate checks: non-blank, within the 140-char cap, a single line."""
    if not line.strip():
        raise ValueError("line is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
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
