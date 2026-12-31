"""Read-only walking checks for gMapGroup_FireOpal. Run with Python 3.9+.

Check the initial static layouts with all objects present. Script destinations
are considered available regardless of progression flags. This does not
simulate cutscenes, NPC movement, battles or changes to tiles at runtime.
"""
from collections import Counter, defaultdict, deque
from functools import lru_cache
import json
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
MAPS = ROOT / "data/maps"
OPPOSITE = {"left": "right", "right": "left", "up": "down", "down": "up"}
DOORS = {"MB_ANIMATED_DOOR", "MB_NON_ANIMATED_DOOR"}
ESCALATORS = {"MB_UP_ESCALATOR", "MB_DOWN_ESCALATOR"}
# These are the game's ordinary walking surfaces currently used in Fire Opal.
# An allowlist keeps water, bike rails, one-way ledges and automatic warps
# out of the flood fill even when they have zero collision.
GRASS = {"MB_TALL_GRASS", "MB_LONG_GRASS"}
GROUND = GRASS | {"MB_NORMAL", "MB_SAND", "MB_SHORT_GRASS", "MB_PUDDLE",
                  "MB_SHALLOW_WATER", "MB_SOUTH_ARROW_WARP"}

BEHAVIORS = re.findall(r"^\s*(MB_\w+),", (ROOT / "include/constants/metatile_behaviors.h").read_text(), re.M)
ATTRIBUTES = dict(re.findall(
    r'gMetatileAttributes_(\w+)\[\] = INCBIN_U16\("([^"]+)"\)',
    (ROOT / "src/data/tilesets/metatiles.h").read_text(),
))


TABLES = dict(re.findall(
    r"const struct Tileset gTileset_(\w+) =\s*\{[^}]*?\.metatileAttributes = gMetatileAttributes_(\w+)",
    (ROOT / "src/data/tilesets/headers.h").read_text(),
))


def words(path):
    data = (ROOT / path).read_bytes()
    return struct.unpack(f"<{len(data) // 2}H", data)


@lru_cache(None)
def behaviors(tileset):
    symbol = tileset.removeprefix("gTileset_")
    return words(ATTRIBUTES[TABLES[symbol]])


def xy(event):
    return event["x"], event["y"]


def neighbors(p):
    x, y = p
    return ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))


def compatible(a, b):
    # Elevation zero connects different heights, including the escalator steps.
    return a == b or a in (0, 15) or b in (0, 15)


def flood(start, adjacent):
    found = {start}
    todo = deque([start])
    while todo:
        for p in adjacent(todo.popleft()):
            if p not in found:
                todo.append(p)
                found.add(p)
    return found


class Area:
    def __init__(self, info, layout):
        self.info = info
        self.name = info["name"]
        self.id = info["id"]
        self.width, self.height = layout["width"], layout["height"]
        self.primary = TABLES[layout["primary_tileset"].removeprefix("gTileset_")]
        self.secondary = layout["secondary_tileset"]
        self.links = info["connections"] or []
        self.errors = []
        blocks = words(layout["blockdata_filepath"])
        if len(blocks) != self.width * self.height:
            raise ValueError(f"{self.name} has {len(blocks)} blocks, expected {self.width * self.height}")
        tables = [behaviors(layout[key]) for key in ("primary_tileset", "secondary_tileset")]
        self.tile = {}
        self.z = {}
        self.ground = set()
        for i, block in enumerate(blocks):
            p = i % self.width, i // self.width
            table, index = divmod(block & 0x3ff, 512)
            try:
                self.tile[p] = BEHAVIORS[tables[table][index] & 0xff]
            except IndexError:
                self.errors.append(f"invalid metatile or behavior at {p}, block {block:#06x}")
                self.tile[p] = "INVALID"
            self.z[p] = block >> 12
            if not block & 0xc00 and self.tile[p] in GROUND and self.z[p] != 1:
                self.ground.add(p)
        self.walk = self.ground - {xy(e) for e in info["object_events"]}
        self.blocks = blocks
        self.required = []

    def steps(self, p):
        return (q for q in neighbors(p) if q in self.walk and compatible(self.z[p], self.z[q]))

    def gates(self, side):
        if side in ("left", "right"):
            x = 0 if side == "left" else self.width - 1
            return {y: (x, y) for y in range(self.height) if (x, y) in self.ground}
        y = 0 if side == "up" else self.height - 1
        return {x: (x, y) for x in range(self.width) if (x, y) in self.ground}

    def check_connections(self, areas):
        if self.info["map_type"] == "MAP_TYPE_INDOOR":
            return
        for link in self.links:
            if link["direction"] not in OPPOSITE or link["map"] not in areas:
                self.errors.append(f"invalid connection {link}")
        for side, opposite in OPPOSITE.items():
            gates = self.gates(side)
            for p in gates.values():
                self.required.append((p, f"{side} gate"))
            linked = set()
            for link in self.links:
                if link["direction"] != side or link["map"] not in areas:
                    continue
                other = areas[link["map"]]
                offset = link["offset"]
                # The adjacent map is drawn with the current map's tile banks.
                if self.primary != other.primary:
                    self.errors.append(f"incompatible primary metatiles at {side} join")
                if self.secondary != other.secondary:
                    for i, block in enumerate(self.blocks):
                        if (block & 0x3ff) < 512:
                            continue
                        x, y = i % self.width, i // self.width
                        depth = {"left": x, "right": self.width-1-x,
                                 "up": y, "down": self.height-1-y}[side]
                        if depth < (8 if side in ("left", "right") else 7):
                            self.errors.append(f"secondary tile visible across {side} join at {(x, y)}")
                            break
                if not any(c["map"] == self.id and c["direction"] == opposite
                           and c["offset"] == -offset for c in other.links):
                    self.errors.append(f"missing reciprocal {side} connection to {other.name}")
                matched = {i + offset for i, q in other.gates(opposite).items()
                           if i + offset in gates and compatible(self.z[gates[i + offset]], other.z[q])}
                if not matched:
                    self.errors.append(f"no {side} crossing to {other.name}")
                linked.update(matched)
            if gates.keys() - linked:
                self.errors.append(f"unmatched {side} gate positions {sorted(gates.keys() - linked)}")

    def check_warp(self, event, areas):
        p = xy(event)
        x, y = p
        behavior = self.tile[p]
        collision = self.blocks[y * self.width + x] & 0xc00
        if event["elevation"] not in (0, self.z[p]):
            self.errors.append(f"wrong warp elevation at {p}")
        if collision and behavior != "MB_ANIMATED_DOOR":
            self.errors.append(f"blocked warp at {p}")
        if behavior in DOORS:
            self.required.append(((x, y + 1), "door approach"))
        elif behavior in ESCALATORS:
            approach = (x + 1, y)
            self.required.append((approach, "escalator approach"))
            if approach not in self.steps(p):
                self.errors.append(f"missing escalator transition at {approach}")
        elif behavior == "MB_SOUTH_ARROW_WARP":
            self.required.append((p, "exit"))
        else:
            self.errors.append(f"warp at {p} has no supported warp behavior ({behavior})")
        other = areas.get(event["dest_map"])
        if not other:
            self.errors.append(f"unknown warp destination at {p}")
            return
        index = int(event["dest_warp_id"])
        if not 0 <= index < len(other.info["warp_events"]):
            self.errors.append(f"bad destination for {p} in {other.name}")
        else:
            # Each League room is entered by script and exits via the League lobby door.
            expected = re.sub(r"_LEAGUE_ROOM\d+$", "_LEAGUE", self.id)
            if other.info["warp_events"][index]["dest_map"] != expected:
                self.errors.append(f"wrong return warp at {other.name} #{index} for {p}")

    def check_events(self, areas):
        used = set()
        interactions = []
        for kind in ("object_events", "bg_events", "coord_events", "warp_events"):
            for event in self.info[kind]:
                p = xy(event)
                if p not in self.tile:
                    self.errors.append(f"{kind} out of bounds at {p}")
                    continue
                if p in used:
                    self.errors.append(f"overlapping events at {p}")
                used.add(p)
                if kind == "warp_events":
                    self.check_warp(event, areas)
                elif kind == "coord_events":
                    self.required.append((p, "trigger"))
                else:
                    if kind == "object_events" and p not in self.ground:
                        self.errors.append(f"object on impassable tile at {p}")
                    interactions.append((p, kind, event))

        start = next((p for p, _ in self.required if p in self.walk), None)
        if start is None:
            self.errors.append("no accessible entrance")
            return
        reached = flood(start, self.steps)
        for p, reason in self.required:
            if p not in reached:
                self.errors.append(f"{reason} at {p} blocked or disconnected from {start}")
        for (x, y), kind, event in interactions:
            for q in neighbors((x, y)):
                if kind == "object_events" and self.tile.get(q) == "MB_COUNTER":
                    q = (2 * q[0] - x, 2 * q[1] - y)
                if q in reached and compatible(self.z[q], event["elevation"]):
                    break
            else:
                self.errors.append(f"cannot interact at {(x, y)} with {event.get('script', kind)}")
        if self.info["map_type"] != "MAP_TYPE_INDOOR" and self.walk - reached:
            self.errors.append(f"disconnected outdoor floor at {min(self.walk - reached)}")
        if self.name.startswith("FireOpalRoute"):
            grass = {p for p, behavior in self.tile.items() if behavior in GRASS}
            if not grass:
                self.errors.append("no encounter grass")
            elif grass - reached:
                self.errors.append(f"{len(grass - reached)} unreachable grass tiles, first at {min(grass - reached)}")


def main():
    names = json.loads((MAPS / "map_groups.json").read_bytes())["gMapGroup_FireOpal"]
    records = json.loads((ROOT / "data/layouts/layouts.json").read_bytes())["layouts"]
    layouts = {layout["id"]: layout for layout in records}
    areas = {}
    edges = defaultdict(set)
    counts = Counter()
    for name in names:
        info = json.loads((MAPS / name / "map.json").read_bytes())
        area = Area(info, layouts[info["layout"]])
        if area.name != name or area.id in areas:
            raise ValueError(f"map name mismatch or duplicate map ID at {name}")
        areas[area.id] = area
        for key in ("object_events", "bg_events", "coord_events", "warp_events"):
            counts[key] += len(info[key])
        edges[area.id].update(c["map"] for c in area.links)
        edges[area.id].update(e["dest_map"] for e in info["warp_events"])
        counts["connections"] += len(area.links)

    warp = re.compile(r"^\s*warp\s+(MAP_FIRE_OPAL_\w+),\s*(-?\d+),\s*(-?\d+)", re.M)
    for source, name in [("entry", "LittlerootTown")] + [(a.id, a.name) for a in areas.values()]:
        for dest, x, y in warp.findall((MAPS / name / "scripts.inc").read_text()):
            areas[dest].required.append(((int(x), int(y)), f"script from {name}"))
            edges[source].add(dest)
            counts["script_landings"] += 1

    for heal in json.loads((ROOT / "src/data/heal_locations.json").read_bytes())["heal_locations"]:
        if not heal["map"].startswith("MAP_FIRE_OPAL_"):
            continue
        areas[heal["map"]].required.append((xy(heal), "Fly"))
        center = areas[heal["respawn_map"]]
        # Defaults from src/data/heal_locations.json.txt.
        p = (heal.get("respawn_x", 7), heal.get("respawn_y", 4))
        center.required.append((p, "blackout"))
        if not any(e.get("local_id") == heal["respawn_npc"] for e in center.info["object_events"]):
            center.errors.append("missing respawn nurse")
        counts["heal_locations"] += 1

    reverse = defaultdict(set)
    for source, destinations in edges.items():
        for dest in destinations:
            reverse[dest].add(source)
    reachable = flood("entry", edges.__getitem__)
    can_return = flood("MAP_FIRE_OPAL_PUEBLO_CANDELA", reverse.__getitem__)
    for area in areas.values():
        if area.id not in reachable:
            area.errors.append("no path from Littleroot Town")
        if area.id not in can_return:
            area.errors.append("no way back to Pueblo Candela")
        area.check_connections(areas)
        area.check_events(areas)
        for issue in area.errors:
            print(f"ERROR {area.name}: {issue}")
    errors = sum(len(a.errors) for a in areas.values())
    print(f"maps={len(areas)}", *(f"{k}={v}" for k, v in counts.items()), f"errors={errors}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
