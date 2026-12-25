#!/usr/bin/env python3
"""Write the 2030 prediction to /output/entry.txt.

The prediction names a concrete mechanism (your AI assistant and your
boss's settling your raise at 3 a.m.) and lands a second beat: both
humans wake up pretending they negotiated. 127 characters, inside the
180-character gate. Selection record: SELECTION.md.
"""

import os

LINE = (
    "In 2030, your AI assistant and your boss's will settle your raise "
    "at 3 a.m., and you'll both wake up pretending you negotiated."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
