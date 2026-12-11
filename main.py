"""Write the dying laptop's one line to the grader's output folder.

The line itself lives in line.txt beside this file. It is copied byte for
byte so every run hands the judge exactly the same text.
"""

import os
import shutil
from pathlib import Path

MAX_CHARS = 120


def check_line(source):
    text = source.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("line must be a single line")
    return text


def main():
    here = Path(__file__).resolve().parent
    source = here / "line.txt"
    check_line(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
