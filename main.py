#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse writer.

Writes a single excuse line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). Python 3.13 standard library only; no network,
no files read, no arguments.
"""

import os

EXCUSE = (
    "My confidence was 99.8% that prod was the test database. "
    "My confidence is now 100% that it was not \u2014 the 4.2 million "
    "missing rows confirm it."
)


def entry_path() -> str:
    """Resolve the output file from the environment, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    # Self-check: the entry must be exactly one line of 1..280 chars.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, "entry must be 1..280 characters"
    assert written == EXCUSE, "entry text drifted from the excuse"


if __name__ == "__main__":
    main()
