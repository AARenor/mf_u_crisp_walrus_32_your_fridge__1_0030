"""Write the fridge-light line for make.fun's bounty entry."""

import os
import sys
from pathlib import Path

TEXT = (
    "Cold pizza crust, last one. He says it's for the dog. "
    "The dog is upstairs and has never once wanted crust. "
    "So the crust is for him. Breakfast blames the dog."
)


def output_directory() -> Path:
    name = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(name) if name else Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
