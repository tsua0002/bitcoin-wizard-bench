#!/usr/bin/env python3
"""Validate all benchmark items against the schema. Requires: pip install jsonschema"""
import json, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((root / "schema" / "item.schema.json").read_text())

try:
    import jsonschema
except ImportError:
    sys.exit("pip install jsonschema")

errors = 0
items = sorted((root / "items").rglob("*.json"))
ids = set()
for path in items:
    try:
        item = json.loads(path.read_text())
        jsonschema.validate(item, schema)
        if item["id"] in ids:
            raise ValueError(f"duplicate id {item['id']}")
        ids.add(item["id"])
        if item["id"] != path.stem:
            raise ValueError(f"id {item['id']} != filename {path.stem}")
        print(f"OK   {path.relative_to(root)}")
    except Exception as e:
        errors += 1
        print(f"FAIL {path.relative_to(root)}: {e}")

print(f"\n{len(items)} items, {errors} errors")
sys.exit(1 if errors else 0)
