"""One-line excuse for breaking production.

Writes a single deadpan excuse (112 characters, gate 1-180) to
/output/entry.txt: the deploy was green, production was not, and the
difference has been filed under 'eventual consistency'.

Deterministic: no input, no randomness, no clock, no network.
Standard library only.
"""

import os
import sys

EXCUSE = (
    "The deploy was green. Production was not. "
    "I have filed the difference under 'eventual consistency' and moved on."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Check the excuse against the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "excuse must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("excuse must not contain control characters")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("excuse must contain letters")
    return True


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if argv[:1] == ["--out"] and len(argv) == 2:
        # --out <dir>: write entry.txt into that directory instead.
        out_dir = argv[1]
    elif argv:
        raise SystemExit("usage: python3 main.py [--out <dir>]")
    validate(EXCUSE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Byte-level read-back check: what was written is exactly the excuse.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == EXCUSE.encode("utf-8"), "read-back mismatch"
    print("wrote %s (%d chars)" % (path, len(EXCUSE)))


if __name__ == "__main__":
    main()
