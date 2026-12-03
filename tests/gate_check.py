"""Local gate check for the entry (mirrors the competition gate).

Run: python3 tests/gate_check.py
Checks /output/entry.txt after a run of main.py: UTF-8, 1-140 chars,
not only whitespace, one line, ASCII only, no trailing newline,
byte-identical to the entry in main.py.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from main import ENTRY  # noqa: E402

OUTPUT = pathlib.Path("/output/entry.txt")


def main() -> int:
    data = OUTPUT.read_bytes()
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 140, f"length {len(text)} not in 1-140"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "not a single line"
    assert all(ord(ch) < 128 for ch in text), "not ASCII"
    assert not text.endswith("\n"), "trailing newline"
    assert data == ENTRY.encode("ascii"), "file != ENTRY in main.py"
    print(f"gate OK: {text!r} ({len(text)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
