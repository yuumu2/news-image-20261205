"""Write the contest PNG and, on request, its matching JPEG preview."""

import argparse
from io import BytesIO
import os
from pathlib import Path

from poster import render


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jpeg", type=Path, help="also write a JPEG from the same render")
    args = parser.parse_args()
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)

    # Both editions share one canvas so their editorial details stay in sync.
    image = render()
    png = BytesIO()
    image.save(png, format="PNG", optimize=True)
    (output / "entry.png").write_bytes(png.getvalue())
    if args.jpeg:
        image.save(args.jpeg, format="JPEG", quality=88, optimize=True)


if __name__ == "__main__":
    main()
