#!/usr/bin/env python3
"""Validate that layout-registry.yaml and layouts.md use the same layout IDs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def extract_registry_ids(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    ids: list[str] = []
    in_layouts = False
    for line in text.splitlines():
        if re.match(r"^layouts:\s*$", line):
            in_layouts = True
            continue
        if not in_layouts:
            continue
        match = re.match(r"^\s*-\s+id:\s*[\"']?([^\"'#\s]+)", line)
        if match:
            ids.append(match.group(1).strip())
    return ids


def extract_layout_doc_ids(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    ids: list[str] = []
    for match in re.finditer(r"^##\s+([a-z0-9][a-z0-9-]+)\s*$", text, re.MULTILINE):
        layout_id = match.group(1)
        if layout_id not in {"design-tokens", "common-element-helpers"}:
            ids.append(layout_id)
    return ids


def duplicates(values: list[str]) -> list[str]:
    seen: set[str] = set()
    dupes: list[str] = []
    for value in values:
        if value in seen and value not in dupes:
            dupes.append(value)
        seen.add(value)
    return dupes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--registry",
        default="references/layout-registry.yaml",
        help="Path to layout-registry.yaml",
    )
    parser.add_argument(
        "--layouts",
        default="references/layouts.md",
        help="Path to layouts.md",
    )
    args = parser.parse_args()

    registry = Path(args.registry)
    layouts = Path(args.layouts)
    if not registry.exists():
        print(f"Missing registry: {registry}", file=sys.stderr)
        return 2
    if not layouts.exists():
        print(f"Missing layouts doc: {layouts}", file=sys.stderr)
        return 2

    registry_ids = extract_registry_ids(registry)
    doc_ids = extract_layout_doc_ids(layouts)

    registry_set = set(registry_ids)
    doc_set = set(doc_ids)
    missing_in_doc = sorted(registry_set - doc_set)
    extra_in_doc = sorted(doc_set - registry_set)
    registry_dupes = duplicates(registry_ids)
    doc_dupes = duplicates(doc_ids)

    print(f"registry_ids={len(registry_ids)} unique={len(registry_set)}")
    print(f"layout_doc_ids={len(doc_ids)} unique={len(doc_set)}")

    ok = True
    if registry_dupes:
        ok = False
        print("Duplicate IDs in registry:", ", ".join(registry_dupes), file=sys.stderr)
    if doc_dupes:
        ok = False
        print("Duplicate IDs in layouts.md:", ", ".join(doc_dupes), file=sys.stderr)
    if missing_in_doc:
        ok = False
        print("Missing in layouts.md:", ", ".join(missing_in_doc), file=sys.stderr)
    if extra_in_doc:
        ok = False
        print("Extra in layouts.md:", ", ".join(extra_in_doc), file=sys.stderr)

    if ok:
        print("OK: registry and layout skeleton IDs match.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
