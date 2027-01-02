#!/usr/bin/env python3
"""Fail-closed consistency guard for the A1/A3 documentary reconciliation."""
from __future__ import annotations
import html
import re
import sys
import unicodedata
from pathlib import Path

EXPECTED_A3 = {f"A3-U-{n:02d}" for n in range(1, 11)}
EXPECTED_GATES = {f"U-{n:02d}" for n in range(1, 16)}
ID_A3 = re.compile(r"\bA3-U-\d{2}\b")
ID_GATE = re.compile(r"\bU-\d{2}(?![.\w-])")
TICK = chr(96)

class InvalidDocument(Exception):
    pass

def require(condition: bool, message: str) -> None:
    if not condition:
        raise InvalidDocument(message)

def norm(text: str) -> str:
    # Decode HTML entities and normalize compatibility forms before inspecting
    # mapping claims. Strip Unicode format controls (including zero-width
    # separators) so they cannot conceal contradictory tokens.
    value = html.unescape(unicodedata.normalize("NFKC", text))
    value = "".join(ch for ch in value if unicodedata.category(ch) != "Cf")
    return value.replace("\u00a0", " ")

def split_row(line: str) -> list[str]:
    """Split Markdown table cells, preserving escaped pipes and code-span pipes."""
    s = line.strip()
    require(s.startswith("|"), f"table row must start with pipe: {s[:100]!r}")
    out, buf = [], []
    in_code = escaped = False
    for ch in s[1:]:
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\":
            buf.append(ch)
            escaped = True
            continue
        if ch == TICK:
            in_code = not in_code
            buf.append(ch)
            continue
        if ch == "|" and not in_code:
            out.append("".join(buf).strip())
            buf = []
            continue
        buf.append(ch)
    require(not in_code, f"unclosed code span in table row: {s[:100]!r}")
    tail = "".join(buf).strip()
    if tail or s.endswith("|"):
        out.append(tail)
    require(len(out) >= 2, f"malformed table row: {s[:100]!r}")
    return out

def read_table(text: str, marker: str, expected_first: str, expected_count: int) -> list[list[str]]:
    lines = text.splitlines()
    hits = [i for i, line in enumerate(lines) if marker in line]
    require(len(hits) == 1, f"expected one table marker {marker!r}, found {len(hits)}")
    hit = hits[0]
    start = hit if lines[hit].lstrip().startswith("|") else next(
        (i for i in range(hit + 1, len(lines)) if lines[i].lstrip().startswith("|")), None
    )
    require(start is not None, f"no table after {marker!r}")
    header = split_row(lines[start])
    require(norm(header[0]).strip(" " + TICK).lower() == expected_first.lower(),
            f"unexpected first header after {marker!r}: {header[0]!r}")
    rows = []
    for line in lines[start + 1:]:
        if not line.lstrip().startswith("|"):
            break
        row = split_row(line)
        require(len(row) == len(header), f"malformed row cell count ({len(row)} != {len(header)}): {line[:120]!r}")
        if any(cell.strip() for cell in row) and all(not cell.strip() or re.fullmatch(r":?-{3,}:?", cell.strip()) for cell in row):
            continue
        rows.append(row)
    require(len(rows) == expected_count, f"{marker!r} expected {expected_count} data rows, found {len(rows)}")
    return rows

def keyed(rows: list[list[str]], key_col: int, label: str) -> dict[str, list[str]]:
    result = {}
    for row in rows:
        key = norm(row[key_col]).strip().strip(TICK)
        require(key not in result, f"duplicate {label} key {key}")
        result[key] = row
    return result

def is_cross_reference_only(text: str) -> bool:
    """Recognize the documented phrase set for a non-primary cross-reference.

    A reference is non-primary only when the text explicitly says
    "cross-reference only" or says that the cross-reference is not the
    primary mapping. Ordinary punctuation (including semicolons) has no
    semantic meaning here.
    """
    value = norm(text).lower()
    has_reference = re.search(r"\\bcross[- ]reference\\b", value) is not None
    explicit_only = re.search(r"\\bcross[- ]reference\\s+only\\b", value) is not None
    explicitly_not_primary = (
        has_reference
        and re.search(r"\\bnot\\b.*\\bprimary\\s+mapping\\b", value) is not None
    )
    return explicit_only or explicitly_not_primary


def primary_gates(cell: str) -> set[str]:
    """Return all primary gate IDs, excluding only explicitly annotated references.

    Multi-gate rows may use semicolons as ordinary prose punctuation. A gate
    is excluded only when its own segment explicitly identifies it as a
    test-command/cross-reference rather than a primary mapping.
    """
    value = norm(cell)
    all_ids = set(ID_GATE.findall(value))
    non_primary = set()
    for segment in re.split(r"[;|]", value):
        lower = segment.lower()
        if "u-13" in lower and (
            "cross-reference" in lower
            or ("test-command" in lower and "reference" in lower)
        ):
            non_primary.update(ID_GATE.findall(segment))
    return all_ids - non_primary

def disposition(text: str, source: str, key: str) -> str:
    value = norm(text).upper()
    if "NEW SUB-QUESTION" in value or ("FLAGGED" in value and "NOT RATIFIED" in value):
        return "NEW SUB-QUESTION"
    found = [name for name in ("SUBSET", "PARTIAL", "SPLIT", "EQUIVALENT", "RELATED", "NONE", "GAP")
             if re.search(rf"\b{name}\b", value)]
    primary = [name for name in found if name != "GAP"]
    require(len(primary) <= 1, f"{source} has conflicting dispositions for {key}: {found}")
    if primary:
        return primary[0]
    require(found == ["GAP"], f"{source} must contain one disposition for {key}; found {found}")
    return "NEW SUB-QUESTION"

def reject_equivalence(row: list[str], key: str) -> None:
    # Check counterpart and note; NFKC catches full-width colon. Optional
    # backslash before pipe catches Markdown-escaped 1\|1.
    value = norm(" | ".join(row[1:])).upper()
    if re.search(r"\b1\s*:\s*1\b|\b1\s*\\?\|\s*1\b|\bEQUIVALENT\b", value):
        raise InvalidDocument(f"{key} has contradictory 1:1/EQUIVALENT wording in a non-equivalent mapping")

def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(".")
    require(len(sys.argv) <= 2, "usage: validate_a1_a3_traceability.py [repository-root]")
    spec = (root / "docs/MVP_FOUNDATION_SPEC.md").read_text(encoding="utf-8")
    trace = (root / "docs/REQUIREMENTS_TRACEABILITY.md").read_text(encoding="utf-8")
    amap = (root / "reports/discovery/A1-requirements-map.md").read_text(encoding="utf-8")

    forward = keyed(read_table(spec, "8.1.2 A3", "A3 ID", 10), 0, "spec forward A3")
    reverse = keyed(read_table(spec, "8.1.3 A1", "Canonical gate", 15), 0, "spec reverse gate")
    mapped = keyed(read_table(amap, "11.2 A3 gates", "A3 ID", 10), 0, "A1 map A3")
    traced = keyed(read_table(trace, "| A3 ID | Canonical A1 gate(s) |", "A3 ID", 10), 0, "traceability A3")

    require(set(forward) == EXPECTED_A3, f"spec forward IDs differ: {sorted(forward)}")
    require(set(mapped) == EXPECTED_A3, f"A1 map IDs differ: {sorted(mapped)}")
    require(set(traced) == EXPECTED_A3, f"traceability IDs differ: {sorted(traced)}")
    require(set(reverse) == EXPECTED_GATES, f"reverse index must contain exactly U-01..U-15: {sorted(reverse)}")

    forward_sets = {gate: set() for gate in EXPECTED_GATES}
    forward_relations = {}
    for a3, row in forward.items():
        reject_equivalence(row, a3)
        gates = primary_gates(row[2])
        require(gates <= EXPECTED_GATES, f"{a3} names non-canonical primary gates: {sorted(gates - EXPECTED_GATES)}")
        for gate in gates:
            forward_sets[gate].add(a3)
        forward_relations[a3] = disposition(row[3], "spec", a3)

    for a3 in sorted(EXPECTED_A3):
        map_row, trace_row = mapped[a3], traced[a3]
        reject_equivalence(map_row, a3)
        reject_equivalence(trace_row, a3)
        expected_gates = primary_gates(forward[a3][2])
        require(primary_gates(map_row[1]) == expected_gates,
                f"{a3} primary gate set differs between spec and A1 map")
        require(primary_gates(trace_row[1]) == expected_gates,
                f"{a3} primary gate set differs between spec and traceability")
        map_relation = disposition(map_row[5], "A1 map", a3)
        trace_relation = disposition(trace_row[4], "traceability", a3)
        require(map_relation == forward_relations[a3],
                f"{a3} disposition differs between spec ({forward_relations[a3]}) and A1 map ({map_relation})")
        require(trace_relation == forward_relations[a3],
                f"{a3} disposition differs between spec ({forward_relations[a3]}) and traceability ({trace_relation})")

    reverse_sets = {}
    for gate, row in reverse.items():
        note = norm(row[2]).lower()
        ids = set() if is_cross_reference_only(note) else set(ID_A3.findall(norm(row[1])))
        require(ids <= EXPECTED_A3, f"{gate} reverse row names non-canonical A3 IDs")
        reverse_sets[gate] = ids
        reject_equivalence(row, gate)
    for gate in EXPECTED_GATES:
        require(reverse_sets[gate] == forward_sets[gate],
                f"{gate} reverse/forward mismatch: reverse={sorted(reverse_sets[gate])}, forward={sorted(forward_sets[gate])}")

    require("REQ-10" in traced["A3-U-02"][2] and "T-10" in traced["A3-U-02"][3],
            "A3-U-02 does not trace imperfect-detection limitation to REQ-10/T-10")
    require("coverage-gap marker" in spec.lower(), "GAP glossary definition missing")
    require("marks a derived, unratified question" in spec.lower(), "NEW SUB-QUESTION glossary definition missing")
    require("coverage-gap marker" in amap.lower() and "new sub-question" in amap.lower(),
            "A1 map does not define GAP and NEW SUB-QUESTION")
    require("§12.4" in trace, "traceability evidence pointer must reference §12.4")

    print("PASS: 10 forward mappings, 15 reverse gates, cross-document gate sets/dispositions, OD-02 limitation and glossary/evidence invariants agree.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except InvalidDocument as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
