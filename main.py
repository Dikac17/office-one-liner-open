#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes a single office one-liner to /output/entry.txt.
Standard library only, deterministic, no trailing newline.
"""

import os

JOKE = (
    "The office plant died, so facilities replaced it with a plastic one "
    "and a sign saying 'please water responsibly.' It's the only thing "
    "here with a clear job description."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def fail(message):
    raise SystemExit("entry failed: " + message)


def main():
    # Pre-write self-check: length must be 1-280 characters and non-blank.
    length = len(JOKE)
    if length < 1 or length > 280:
        fail("joke length %d outside 1-280 characters" % length)
    if not JOKE.strip():
        fail("joke is only whitespace")
    if JOKE.endswith("\n"):
        fail("joke must not end with a newline")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)

    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back verification: exact bytes, no trailing newline.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != JOKE:
        fail("read-back content does not match the joke exactly")
    if written.endswith("\n"):
        fail("output ends with a newline")
    if len(written) < 1 or len(written) > 280:
        fail("written length %d outside 1-280 characters" % len(written))

    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(written)))


if __name__ == "__main__":
    main()
