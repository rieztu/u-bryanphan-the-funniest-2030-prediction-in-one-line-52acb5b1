#!/usr/bin/env python3
"""Write one funny, realistic prediction about the world in 2030."""

import os
from pathlib import Path


LINE = (
    "In 2030, AI will run our meetings and robots will make our coffee, "
    "but the office printer from 2019 will still only work if we apologize first."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
