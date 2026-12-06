"""Write the contest PNG and, optionally, its repository JPEG preview."""

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poster import render


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jpeg", type=Path, help="also save a JPEG at this path")
    args = parser.parse_args()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    image = render()
    image.save(output_dir / "entry.png", compress_level=9)
    if args.jpeg is not None:
        image.save(args.jpeg, quality=88, optimize=True)


if __name__ == "__main__":
    main()
