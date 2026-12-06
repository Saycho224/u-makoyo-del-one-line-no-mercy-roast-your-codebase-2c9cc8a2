"""Write the one-line roast to /output/entry.txt.

Reads the roast from the entry.txt shipped beside this script and
writes it, stripped of surrounding whitespace, to the output path
the grader reads. Deterministic: same input, same bytes, every run.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not line:
        raise ValueError("entry.txt is empty or only whitespace")
    if len(line) > 180:
        raise ValueError(f"entry is {len(line)} chars, over the 180-char gate")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
