"""Straightened a Bauble Instead — one-line entry.

The tree itself, on Christmas morning, after weeks of holding a crooked
star, tinsel in its branches, and the cat: someone finally noticed,
and fixed the wrong thing.
"""

import os

ENTRY = (
    "I've held your star at a painful tilt since December 1st, endured "
    "tinsel in my branches and the cat, and this Christmas morning "
    "someone finally noticed—then straightened a bauble instead."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 200, f"entry must be 1-200 characters, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be only whitespace"


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
