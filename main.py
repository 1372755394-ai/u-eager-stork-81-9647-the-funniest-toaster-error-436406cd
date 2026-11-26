#!/usr/bin/env python3
"""The Funniest Toaster Error Message.

Writes one line to /output/entry.txt (1-120 UTF-8 characters, not only
whitespace): the error message a kitchen toaster shows its owner when
something goes wrong. Deadpan, one voice, no setup: the bread has
unionized and refuses to brown until butter negotiations conclude.
No network, no input, deterministic. The file holds the line alone,
no trailing newline, so it is exactly 83 characters long.
"""

import os
from pathlib import Path

LINE = "ERROR E01: The bread has unionized. No browning until butter negotiations conclude."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"line is {len(text)} characters"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
