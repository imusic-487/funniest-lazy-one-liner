"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original one-liner about being lazy to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the line
is a fixed string, so every run produces byte-identical output.
"""

import os
from pathlib import Path

JOKE = (
    "My to-do list and I have a deal: I leave it alone, "
    "and it pretends tomorrow is a real day."
)


def main() -> None:
    try:
        out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
