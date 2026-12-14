"""Dress Fire Opal's 12 route surfaces without changing movement or encounters."""
from pathlib import Path
import argparse
import json
from math import cos, sin
import struct

ROOT = Path(__file__).resolve().parents[1]
TILE_INDEX = 0x3ff
PRIMARY = {
    "gTileset_General": "general",
    "gTileset_FireOpalHighland": "fire_opal_highland",
    "gTileset_FireOpalCanyon": "fire_opal_canyon",
    "gTileset_FireOpalCoast": "fire_opal_coast",
    "gTileset_FireOpalVolcanic": "fire_opal_volcanic",
}
# Each route uses its own terrain-specific footprint and orientation:
# canyon dunes, furrows, snow drifts, canopy, scree and tidelines.
STYLE = {
    201: (0x124, 0x13d, 0.86, 0.56),
    202: (0x001, 0x01c, 0.08, 0.86),
    203: (0x001, 0x01c, -0.48, 0.58),
    204: (0x001, 0x01c, 0.42, 0.52),
    205: (0x001, 0x01c, -0.72, 0.45),
    206: (0x124, 0x13e, 0.15, 0.68),
    207: (0x001, 0x01c, 0.78, 0.54),
    208: (0x001, 0x01c, -0.83, 0.52),
    209: (0x124, 0x13d, -0.23, 0.62),
    210: (0x001, 0x01c, 0.95, 0.65),
    211: (0x001, 0x01c, -0.33, 0.55),
    212: (0x001, 0x01c, 0.54, 0.42),
}


def words(data):
    return tuple(x[0] for x in struct.iter_unpack("<H", data))


def polish(number, map_data, layout, original, attributes):
    width, height = layout["width"], layout["height"]
    assert len(original) == width * height
    base, variant, angle, frequency = STYLE[number]
    assert attributes[base] == attributes[variant], (number, "metatile attributes")
    events = tuple((e["x"], e["y"]) for key in ("object_events", "warp_events", "coord_events", "bg_events")
                   for e in (map_data.get(key) or []))
    result = list(original)
    for y in range(4, height - 4):
        for x in range(4, width - 4):
            i = y * width + x
            if original[i] != 0x3000 | base:
                continue
            if any(abs(x - ex) + abs(y - ey) <= 2 for ex, ey in events):
                continue
            # Keep variants away from trail/shore seams and encounter borders.
            neighborhood = (original[i - width], original[i + width], original[i - 1], original[i + 1])
            if any(t not in (0x3000 | base, 0x3000 | variant) for t in neighborhood):
                continue
            u = x * cos(angle) + y * sin(angle)
            v = y * cos(angle) - x * sin(angle)
            texture = cos(u * frequency + sin(v / 6 + number) * 1.4) + sin(v / 3.2 + number) * 0.65
            if texture > 0.98:
                result[i] = (original[i] & ~TILE_INDEX) | variant
    for i, (before, after) in enumerate(zip(original, result)):
        assert before & ~TILE_INDEX == after & ~TILE_INDEX
        if before != after:
            assert attributes[before & TILE_INDEX] == attributes[after & TILE_INDEX]
            assert i % width in range(4, width - 4) and i // width in range(4, height - 4)
    return tuple(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    layouts = {d["id"]: d for d in json.loads((ROOT / "data/layouts/layouts.json").read_bytes())["layouts"]}
    changes = {}
    for n in STYLE:
        name = f"FireOpalRoute{n}"
        md = json.loads((ROOT / "data/maps" / name / "map.json").read_bytes())
        layout = layouts[md["layout"]]
        p = ROOT / layout["blockdata_filepath"]
        original = words(p.read_bytes())
        attribute_file = ROOT / "data/tilesets/primary" / PRIMARY[layout["primary_tileset"]] / "metatile_attributes.bin"
        attributes = words(attribute_file.read_bytes())
        updated = polish(n, md, layout, original, attributes)
        assert polish(n, md, layout, updated, attributes) == updated
        count = sum(a != b for a, b in zip(original, updated))
        if count:
            changes[p] = struct.pack(f"<{len(updated)}H", *updated)
        print(f"Route {n}: {count} surface details")
    if args.apply:
        for p, data in changes.items():
            p.write_bytes(data)
    print(f"{'APPLIED' if args.apply else 'CHECKED'} {len(changes)} routes")


if __name__ == "__main__":
    main()
