"""One Line for the Best Perfume in the World — make.fun entry.

Writes a single 106-character perfume line to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only.
"""
import os
from pathlib import Path

LINE = (
    "One spray at dawn, and by midnight strangers still ask your name "
    "\u2014 that's not perfume, that's a signature."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
