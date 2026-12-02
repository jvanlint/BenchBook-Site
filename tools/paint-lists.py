#!/usr/bin/env python3
"""Checks the paint lists in assets/paints and writes paint-lists.json beside them.

BenchBook reads the manifest to offer the lists when a library is new and from
Paints › Add Paint Lists…. Run this after adding or changing a list:

    python3 tools/paint-lists.py

The format is in the app's spec: behaviour.md › Paint lists.
"""
import csv
import json
import pathlib
import re
import sys

FOLDER = pathlib.Path(__file__).resolve().parent.parent / "assets" / "paints"
HEADER = ["Brand", "Range", "Code", "Name", "Type", "Standard", "Colour"]
TYPES = {
    "Water-based acrylic", "Alcohol-compatible acrylic", "Lacquer", "Enamel", "Oil paint",
    "Polyurethane-based paint", "Acrylic wash", "Enamel wash", "Pigment", "Marker", "Other",
}
SWATCHES = 8


def read(path):
    problems = []
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != HEADER:
        return None, [f"{path.name}: the first row must be {','.join(HEADER)}"]
    brands, ranges, keys = set(), {}, set()
    for line, row in enumerate(rows[1:], start=2):
        if len(row) != len(HEADER):
            problems.append(f"{path.name} line {line}: {len(row)} values, not {len(HEADER)}")
            continue
        brand, range_, code, name, type_, _, colour = (v.strip() for v in row)
        if not brand or not range_ or not code or not name:
            problems.append(f"{path.name} line {line}: brand, range, code and name are required")
            continue
        if type_ and type_ not in TYPES:
            problems.append(f"{path.name} line {line}: unknown type {type_!r}")
        if colour and not re.fullmatch(r"#[0-9A-F]{6}", colour):
            problems.append(f"{path.name} line {line}: colour {colour!r} isn't like #4A5A6B")
        key = (range_.lower(), re.sub(r"[\s\-_./]", "", code.lower()))
        if key in keys:
            problems.append(f"{path.name} line {line}: {range_} {code} is already in the list")
        keys.add(key)
        brands.add(brand)
        entry = ranges.setdefault(range_, {"name": range_, "paints": 0, "types": set(), "colours": []})
        entry["paints"] += 1
        entry["types"].add(type_)
        if colour:
            entry["colours"].append(colour)
    if len(brands) != 1:
        problems.append(f"{path.name}: one brand per list, found {sorted(brands)}")
    if problems:
        return None, problems

    def summary(entry):
        out = {"name": entry["name"], "paints": entry["paints"]}
        if len(entry["types"]) == 1 and "" not in entry["types"]:
            out["type"] = next(iter(entry["types"]))
        colours = entry["colours"]
        if colours:
            step = max(1, len(colours) // SWATCHES)
            out["swatches"] = colours[::step][:SWATCHES]
        return out

    return {
        "file": path.name,
        "brand": brands.pop(),
        "paints": len(rows) - 1,
        "ranges": [summary(e) for e in ranges.values()],
    }, []


def main():
    lists, problems = [], []
    for path in sorted(FOLDER.glob("*.csv")):
        entry, found = read(path)
        problems += found
        if entry:
            lists.append(entry)
    seen = {}
    for entry in lists:
        for range_ in entry["ranges"]:
            key = (entry["brand"].lower(), range_["name"].lower())
            if key in seen:
                problems.append(f"{entry['file']}: {entry['brand']} {range_['name']} is also in {seen[key]}")
            seen[key] = entry["file"]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    manifest = {"format": 1, "lists": lists}
    (FOLDER / "paint-lists.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"paint-lists.json: {len(lists)} lists, {sum(e['paints'] for e in lists)} paints")


if __name__ == "__main__":
    main()
