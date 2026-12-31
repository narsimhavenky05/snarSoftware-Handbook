#!/usr/bin/env python3
"""Refresh note bodies and validate catalog paths before publishing."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1] / "docs"
path = root / "catalog.json"
notes = json.loads(path.read_text(encoding="utf-8"))
seen = set()
for note in notes:
    target = (root / note["path"]).resolve()
    assert target.is_relative_to(root) and target.suffix == ".md"
    assert note["path"] not in seen
    seen.add(note["path"])
    note["body"] = target.read_text(encoding="utf-8")
assert seen == {str(p.relative_to(root)) for p in root.rglob("*.md")}, "Add metadata for each new note to the catalog"
path.write_text(json.dumps(notes, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Verified {len(notes)} notes")
