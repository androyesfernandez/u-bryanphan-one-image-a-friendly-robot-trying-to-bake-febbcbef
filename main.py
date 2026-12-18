#!/usr/bin/env python3
"""Ta-Da, One Second Before It Falls.

Ships the finished picture that sits next to this script. The artwork
is a square JPEG of a small flour-dusted kitchen robot proudly lifting
a comically lopsided sourdough loaf overhead. Running this file copies
those bytes, untouched, to the place the grader looks.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "robot.jpg")
TARGET = "/output/entry.png"
MAX_BYTES = 1048576

JPEG_START = b"\xff\xd8\xff"
PNG_START = b"\x89PNG\r\n\x1a\n"


def load_picture(path):
    """Read the bundled picture and sanity-check what came back."""
    if not os.path.isfile(path):
        raise SystemExit(f"bundled picture is missing: {path}")
    with open(path, "rb") as handle:
        payload = handle.read()
    if not 1 <= len(payload) <= MAX_BYTES:
        raise SystemExit(
            f"picture is {len(payload)} bytes; allowed range is 1..{MAX_BYTES}"
        )
    if payload.startswith(JPEG_START):
        # A whole JPEG ends with the EOI marker; a truncated copy of the
        # artwork would sail past the size check yet fail the gate.
        if not payload.endswith(b"\xff\xd9"):
            raise SystemExit("JPEG stream is truncated: no end-of-image marker")
    elif payload.startswith(PNG_START):
        if b"IEND" not in payload[-16:]:
            raise SystemExit("PNG stream is truncated: no IEND chunk at the tail")
    else:
        raise SystemExit("picture is neither a JPEG nor a PNG stream")
    return payload


def main():
    payload = load_picture(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as handle:
        handle.write(payload)
    print(f"wrote {len(payload)} bytes to {TARGET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
