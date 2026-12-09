#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule, a single sentence of at most 200 characters,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The rule targets the silent-success trap: a call that returns success
while nothing actually changed. The move it hands over is concrete and
usable the same day: stop trusting the return code, assert the side
effect you expected, then find the branch that skipped it.
"""

import os
import sys

# The rule: one sentence, 154 characters, no trailing newline in the file.
RULE = (
    "When a call returns success but nothing changed, stop trusting "
    "the return code: assert the side effect you expected, then find "
    "the branch that skipped it."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() != text:
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> int:
    validate(RULE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)
    print(RULE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
