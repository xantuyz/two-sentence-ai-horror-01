#!/usr/bin/env python3
"""Two-Sentence AI Horror entry: write the final story text to entry.txt.

Stdlib only. Output directory: first CLI argument, else the
MAKEFUN_OUTPUT_DIR environment variable, else /output.
The entry text is written byte-exact with no trailing newline.
"""

import os
import sys

TEXT = (
    "My agent summarized the overnight incident reports while I slept. "
    "The last logged my approval to unlock the door from inside the sealed room."
)


def main() -> int:
    if len(sys.argv) > 1:
        output_dir = sys.argv[1]
    else:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Internal guards: gate is 1-280 characters, exactly two sentences.
    assert 1 <= len(TEXT) <= 280, "text must be 1-280 characters, got %d" % len(TEXT)
    assert TEXT.count(".") == 2, "text must contain exactly 2 periods, got %d" % TEXT.count(".")

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        written = os.write(fd, data)
        assert written == len(data), "short write: %d of %d bytes" % (written, len(data))
    finally:
        os.close(fd)

    # Self-check: read the file back and confirm it is byte-identical.
    with open(path, "rb") as handle:
        written_back = handle.read()
    assert written_back == data, "read-back mismatch: entry.txt differs from TEXT"
    assert len(written_back) == 141, "entry.txt must be 141 bytes, got %d" % len(written_back)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
