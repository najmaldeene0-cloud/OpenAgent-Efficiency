#!/usr/bin/env python3
"""Focused consistency guard for the A1/A3 documentary reconciliation.

Uses only Python's standard library. This is a narrow invariant checker, not a
general Markdown parser or proof of semantic equivalence.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

EXPECTED_IDS = {f"A3-U-{n:02d}" for n in range(1, 11)}
TICK = chr(96)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def cells(line: str) -> list[str]:
    return [part.strip() for part in line.strip().strip("|").split("|")]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".", help="repository root or fixture root")
    root = Path(parser.parse_args().root)
    spec = (root / "docs/MVP_FOUNDATION_SPEC.md").read_text(encoding="utf-8")
    trace = (root / "docs/REQUIREMENTS_TRACEABILITY.md").read_text(encoding="utf-8")
    amap = (root / "reports/discovery/A1-requirements-map.md").read_text(encoding="utf-8")
    lines = spec.splitlines()

    try:
        forward_start = next(i for i, line in enumerate(lines) if "8.1.2 A3" in line)
        reverse_start = next(i for i, line in enumerate(lines) if "8.1.3 A1" in line)
    except StopIteration:
        fail("spec is missing the expected forward/reverse crosswalk headings")

    forward: dict[str, tuple[str, str]] = {}
    for line in lines[forward_start:reverse_start]:
        if not line.startswith("|") or "A3-U-" not in line:
            continue
        row = cells(line)
        if len(row) < 5:
            continue
        a3 = row[0].strip(TICK)
        gate = row[2].strip(TICK).split()[0]
        disposition = row[3].split()[0].upper()
        if a3.startswith("A3-U-"):
            forward[a3] = (gate, disposition)

    reverse: dict[str, tuple[str, str]] = {}
    reverse_end = next((i for i in range(reverse_start + 1, len(lines)) if lines[i].startswith("#### ")), len(lines))
    for line in lines[reverse_start:reverse_end]:
        if not line.startswith("|") or not re.search(r"U-\d{2}", line):
            continue
        row = cells(line)
        if len(row) < 3:
            continue
        gate = row[0].strip(TICK)
        reverse[gate] = (row[1], row[2])

    if set(forward) != EXPECTED_IDS:
        fail(f"spec forward crosswalk IDs differ: found {sorted(forward)}")

    for a3, (gate, disposition) in forward.items():
        if disposition != "SUBSET":
            continue
        if gate not in reverse:
            fail(f"missing reverse-index row for {gate} ({a3})")
        counterparts, note = reverse[gate]
        if a3 not in counterparts:
            fail(f"reverse index for {gate} omits {a3}")
        if re.search(r"\b1\s*:\s*1\b|\bEQUIVALENT\b", note, re.IGNORECASE):
            fail(f"{a3} is SUBSET in forward map but 1:1/EQUIVALENT in reverse index")
        if not re.search(r"\bSUBSET\b", note, re.IGNORECASE):
            fail(f"{a3} is SUBSET in forward map but reverse note does not say SUBSET")

    for label, content in (("traceability", trace), ("A1 map", amap)):
        ids = set(re.findall(r"(A3-U-\d{2})", content))
        if not EXPECTED_IDS.issubset(ids):
            fail(f"{label} is missing one or more A3-U-01..A3-U-10 identifiers")

    trace_u02 = next(
        (line for line in trace.splitlines() if "A3-U-02" in line and line.startswith("|")),
        "",
    )
    if "REQ-10" not in trace_u02 or "T-10" not in trace_u02:
        fail("A3-U-02 does not trace the mandatory imperfect-detection limitation to REQ-10/T-10")

    if "coverage-gap marker" not in spec:
        fail("spec glossary does not define GAP as a coverage-gap marker")
    if "NEW SUB-QUESTION marks a derived" not in spec:
        fail("spec glossary does not define NEW SUB-QUESTION")
    if "GAP" not in amap or "NEW SUB-QUESTION" not in amap:
        fail("A1 map does not explain GAP and NEW SUB-QUESTION markers")
    if "§12.4" not in trace:
        fail("traceability evidence pointer does not reference focused §12.4 evidence")

    print(
        "PASS: 10 A3 IDs present; SUBSET reverse mappings are not 1:1/EQUIVALENT; "
        "OD-02 limitation maps to REQ-10/T-10; glossary markers and evidence pointer are consistent."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
