#!/usr/bin/env python3
"""Write the elevator's one-line excuse to the output directory."""

import os
from pathlib import Path


EXCUSE = (
    "I stopped between 7 and 8 because the man from 8B mashed Close Door "
    "three times and his cologne was one spritz from filing a smoke report."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
