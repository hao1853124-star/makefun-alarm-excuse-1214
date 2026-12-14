#!/usr/bin/env python3
"""Statement from the alarm clock, in its own defence.

The clock did its job at seven, was launched into a sock
drawer, and needed a moment.  This validator keeps the
first-person voice and the relationship punchline, then
writes the line to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 200
DUTY = "I rang at seven"
ASSAULT = "you launched me into a sock drawer"
FEELINGS = "needed a minute to process our relationship"


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; the clock rejects it")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; ring cleanly")
    return raw.decode("utf-8")


def statement(line: str) -> list[str]:
    gaps = []
    if "\n" in line:
        gaps.append("one line; clocks do not file essays")
    if not 1 <= len(line) <= CAP:
        gaps.append(f"{len(line)} chars, cap is {CAP}")
    if not line.startswith(DUTY):
        gaps.append("the clock must open with its alibi")
    for beat in (ASSAULT, FEELINGS):
        if beat not in line:
            gaps.append(f"missing beat: {beat!r}")
    if line.index(ASSAULT) > line.index(FEELINGS):
        gaps.append("launch first, feelings after")
    if " I " not in line and not line.startswith("I "):
        gaps.append("first person: the alarm is speaking")
    for cliche in ("battery died", "power cut", "daylight saving"):
        if cliche in line.lower():
            gaps.append(f"stock excuse banned: {cliche}")
    if not 14 <= len(line.split()) <= 26:
        gaps.append("short enough to say from inside a drawer")
    if not line.endswith("."):
        gaps.append("end with a full stop; snooze is over")
    if "frankly I needed" not in line:
        gaps.append("the clock's candour needs its 'frankly'")
    return gaps


def main() -> int:
    line = read_entry()
    gaps = statement(line)
    if gaps:
        for gap in gaps:
            print(f"gap: {gap}", file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    print(f"statement accepted: {len(line)}/{CAP} chars, "
          f"{len(line.split())} words, relationship processing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
