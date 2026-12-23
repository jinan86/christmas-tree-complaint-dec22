#!/usr/bin/env python3
"""Christmas tree complaint one-line entry writer."""

import os
from pathlib import Path

ENTRY = (
    "I've held your star at a painful tilt since December 1st, "
    "endured tinsel in my branches and the cat, and this Christmas "
    "morning someone finally noticed—then straightened a bauble instead."
)


def validate(entry: str) -> None:
    """Ensure the entry satisfies the one-line competition constraints."""
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 200, (
        f"entry must be 1-200 characters, got {len(entry)}"
    )
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be whitespace only"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
