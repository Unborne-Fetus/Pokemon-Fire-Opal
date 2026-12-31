"""Build the individual Fire Opal trails, retaining live events and map joins.

By default only run the checks. Pass --apply to replace all twelve routes.
All plan positions are local, in 16px blocks. The first trail in each
plan is the wide through road. Others are spurs or return loops.
"""
import argparse
import json
import struct
from pathlib import Path

from fire_opal_route_redesign import neighbors, passable, reachable, segment

ROOT = Path(__file__).resolve().parents[1]
TREE = (0x5D4, 0x5D5, 0x5DC, 0x5DD, 0x5E4, 0x5E5)
PALM = (0x42A, 0x45C, 0x535, 0x53F, 0x5A2, 0x5B6)
TRAILS = {
    # Cactus Bend: follow a dry arroyo, with a west rim shortcut.
    201: [
        [(16, 53), (16, 48), (21, 45), (25, 41), (25, 36), (16, 31), (10, 31), (10, 25), (16, 22), (20, 19), (20, 11), (16, 8), (16, 0)],
        [(16, 48), (9, 44), (8, 36), (10, 31)],
        [(10, 25), (6, 21), (6, 15), (11, 12), (16, 8)],
    ],
    # Orchard Lane: cultivated rows on either side of the irrigation canal.
    202: [
        [(0, 15), (8, 15), (12, 11), (20, 11), (23, 14), (27, 14), (27, 18), (39, 18), (42, 15), (53, 15)],
        [(12, 11), (12, 5), (29, 5), (33, 7), (38, 7), (42, 11), (42, 15)],
        [(27, 18), (27, 24), (19, 24), (13, 21), (8, 15)],
    ],
    # Nival Overlook: switchbacks cut into the east face.
    203: [
        [(17, 0), (17, 6), (26, 11), (26, 23), (21, 27), (10, 27), (7, 31), (7, 40), (13, 44), (22, 44), (22, 49), (17, 53), (17, 57)],
        [(17, 6), (12, 10), (12, 17), (9, 21), (10, 27)],
        [(26, 23), (27, 32), (23, 36), (23, 41), (22, 44)],
        [(7, 40), (7, 45), (13, 44)],
    ],
    # Mistwood: split the canopy into three linked clearings.
    204: [
        [(17, 0), (17, 8), (10, 13), (10, 20), (15, 24), (22, 24), (22, 31), (17, 36), (17, 51)],
        [(17, 8), (24, 10), (26, 16), (22, 24)],
        [(15, 24), (10, 28), (7, 29), (7, 39), (10, 41), (17, 43)],
    ],
    # Cantera Ridge: a high walk north of a sheltered glen.
    205: [
        [(0, 16), (10, 16), (15, 10), (21, 10), (25, 15), (30, 17), (36, 17), (41, 22), (48, 22), (51, 16), (55, 16)],
        [(10, 16), (14, 22), (20, 24), (27, 23), (30, 17)],
        [(36, 17), (36, 11), (40, 8), (45, 8), (51, 16)],
    ],
    # Golden Dunes: a long palm crescent and a southern dune walk.
    206: [
        [(0, 16), (8, 16), (13, 10), (20, 10), (26, 15), (33, 18), (39, 18), (47, 12), (51, 12), (54, 16), (57, 16)],
        [(8, 16), (12, 20), (18, 20), (26, 15)],
        [(39, 18), (43, 22), (50, 22), (53, 18), (54, 16)],
    ],
    # Windwood: two paths around a river pool meet at a footbridge.
    207: [
        [(17, 55), (17, 48), (24, 42), (24, 31), (10, 31), (10, 24), (13, 19), (13, 12), (17, 7), (17, 0)],
        [(17, 48), (10, 46), (7, 41), (7, 35), (10, 31)],
        [(13, 19), (22, 19), (25, 15), (24, 9), (17, 7)],
    ],
    # Obsidian Pass: interlocking shelves with a western spur.
    208: [
        [(41, 21), (35, 21), (29, 27), (16, 27), (12, 23), (12, 15), (18, 11), (21, 6), (21, 0)],
        [(29, 27), (26, 34), (16, 35), (9, 30), (12, 23)],
        [(12, 15), (10, 15), (7, 11), (7, 6), (14, 6), (18, 11)],
    ],
    # Candela Cove: follow the strand to the eastern half of the cove.
    209: [
        [(43, 16), (36, 16), (30, 12), (22, 12), (16, 16), (16, 21), (13, 22)],
        [(30, 12), (29, 18), (25, 21), (16, 21)],
        [(22, 12), (16, 7), (10, 7), (8, 10), (8, 16), (13, 22)],
    ],
    # Highland Lookout: wind around the frozen tarn.
    210: [
        [(16, 47), (16, 39), (21, 34), (21, 30), (17, 26), (9, 25), (7, 19), (7, 12), (13, 9), (17, 9)],
        [(21, 30), (25, 25), (25, 15), (21, 10), (17, 9)],
        [(7, 12), (6, 7), (9, 5)],
    ],
    # Estela Woodland: wind between the pools to the eastern glade.
    211: [
        [(0, 16), (9, 16), (15, 12), (20, 12), (27, 19), (36, 19), (42, 14), (42, 10)],
        [(9, 16), (10, 23), (17, 26), (23, 26), (27, 19)],
        [(20, 12), (26, 7), (35, 7), (42, 9), (42, 10)],
        [(10, 23), (7, 25)],
    ],
    # Cinder Lookout: two volcanic bowls and a north rim overlook.
    212: [
        [(17, 45), (17, 38), (23, 33), (23, 24), (18, 20), (10, 20), (7, 16), (7, 10), (12, 7), (18, 8)],
        [(23, 33), (16, 33), (10, 30), (10, 20)],
        [(23, 24), (28, 20), (28, 13), (24, 7), (18, 8)],
    ],
}

# Terrain masses: center x/y and half-spans. Rock faces are stepped,
# while woodlands and fields follow rounded contours.
RIDGES = {
    201: [(4, 6, 7, 6), (27, 8, 6, 8), (14, 16, 4, 3), (29, 28, 7, 7), (3, 31, 4, 7), (16, 38, 5, 4), (3, 50, 7, 6), (29, 48, 5, 7)],
    203: [(2, 8, 7, 8), (31, 5, 5, 4), (18, 17, 5, 6), (2, 26, 4, 9), (30, 38, 4, 5), (15, 34, 5, 4), (5, 53, 8, 6), (31, 51, 6, 7)],
    205: [(6, 5, 8, 7), (18, 17, 4, 3), (28, 4, 7, 7), (36, 28, 7, 6), (5, 26, 6, 6), (21, 30, 7, 3), (43, 14, 4, 3), (53, 6, 4, 6), (52, 30, 5, 5)],
    208: [(4, 21, 5, 6), (21, 19, 6, 5), (33, 6, 9, 8), (4, 35, 6, 6), (35, 35, 6, 9), (14, 0, 3, 4), (22, 41, 9, 3)],
    210: [(3, 5, 3, 5), (28, 5, 6, 7), (2, 31, 9, 5), (28, 39, 6, 7), (15, 17, 5, 4), (10, 46, 4, 5)],
    212: [(3, 37, 9, 7), (29, 36, 5, 6), (17, 26, 4, 4), (18, 13, 7, 4), (2, 18, 3, 8), (31, 5, 6, 5), (31, 22, 3, 8), (4, 3, 6, 4)],
}
SHELVES = {
    201: [(2, 5, 8), (24, 11, 5), (24, 26, 6), (14, 39, 6), (2, 49, 6)],
    203: [(2, 10, 6), (15, 16, 7), (3, 52, 7), (12, 34, 7), (27, 51, 5)],
    205: [(2, 6, 11), (24, 5, 9), (2, 26, 7), (33, 27, 7)],
    208: [(26, 5, 13), (28, 10, 9), (17, 19, 9), (2, 19, 6), (32, 33, 8), (2, 35, 6)],
    210: [(24, 6, 6), (13, 17, 6), (2, 32, 7), (24, 39, 6)],
    212: [(2, 37, 9), (26, 34, 6), (27, 5, 5)],
}
GROVES = {
    202: [(4, 6, 5, 7), (5, 25, 6, 6), (48, 6, 6, 5), (49, 25, 6, 4)],
    203: [(5, 16, 4, 5), (25, 7, 6, 4), (17, 37, 6, 7), (3, 46, 4, 6), (29, 44, 4, 6), (11, 50, 5, 4)],
    204: [(5, 7, 9, 7), (27, 4, 7, 5), (17, 16, 4, 6), (3, 22, 5, 8), (28, 25, 5, 9), (14, 31, 4, 5), (4, 47, 8, 8), (27, 44, 9, 10)],
    205: [(16, 5, 6, 4), (24, 26, 5, 4), (46, 28, 7, 4), (9, 22, 4, 5)],
    206: [(4, 6, 8, 6), (26, 6, 7, 5), (49, 5, 8, 6), (19, 15, 4, 3), (42, 23, 4, 3)],
    207: [(7, 6, 8, 8), (28, 5, 6, 6), (19, 13, 4, 5), (5, 20, 6, 11), (29, 28, 5, 13), (15, 40, 5, 5), (4, 51, 9, 7), (26, 49, 7, 8)],
    209: [(4, 6, 5, 8), (24, 4, 10, 5), (38, 7, 7, 7), (13, 14, 4, 4), (35, 19, 4, 4)],
    210: [(4, 16, 4, 6), (22, 7, 5, 5), (26, 26, 6, 5), (12, 31, 6, 5), (5, 41, 7, 5), (21, 44, 4, 5)],
    211: [(4, 6, 7, 8), (14, 5, 7, 4), (17, 19, 5, 5), (32, 13, 5, 4), (37, 26, 10, 7), (5, 27, 6, 5), (42, 4, 5, 5)],
}
FIELDS = {
    201: [(7, 17, 5, 4), (22, 23, 5, 4), (4, 40, 5, 4), (23, 48, 4, 3)],
    202: [(19, 8, 5, 1), (18, 14, 4, 1), (34, 12, 5, 1), (35, 22, 5, 1), (45, 19, 3, 1)],
    203: [(8, 13, 4, 3), (28, 19, 4, 4), (10, 37, 3, 5), (16, 48, 5, 4)],
    204: [(13, 11, 4, 3), (25, 18, 4, 3), (12, 28, 5, 4), (20, 41, 4, 5)],
    205: [(11, 12, 4, 4), (22, 21, 5, 4), (31, 12, 5, 4), (48, 10, 4, 3)],
    206: [(12, 6, 5, 4), (21, 19, 5, 4), (38, 11, 5, 4), (48, 18, 5, 4)],
    207: [(9, 15, 4, 3), (25, 11, 3, 3), (20, 36, 5, 3), (9, 43, 4, 4)],
    208: [(11, 6, 4, 4), (29, 18, 4, 4), (16, 31, 5, 3)],
    209: [(10, 11, 4, 3), (22, 16, 4, 4), (33, 10, 4, 4)],
    210: [(11, 13, 4, 3), (21, 24, 5, 4), (11, 39, 4, 4)],
    211: [(11, 25, 4, 4), (25, 21, 3, 3), (29, 9, 4, 4), (38, 11, 4, 4)],
    212: [(12, 11, 4, 3), (28, 25, 4, 4), (12, 34, 5, 4)],
}
FLOWERS = {
    202: [(8, 6), (12, 15), (24, 19), (39, 9), (27, 26), (46, 23)],
    204: [(10, 37), (9, 43), (3, 20), (23, 12), (14, 5), (18, 21), (27, 32)],
    205: [(14, 16), (33, 21), (44, 18), (41, 3)],
    206: [(6, 11), (14, 14), (34, 7), (42, 14), (54, 10)],
    207: [(8, 40), (12, 48), (16, 21), (18, 8), (4, 27), (24, 36), (28, 16)],
    209: [(17, 3), (12, 11), (23, 9), (31, 16)],
    211: [(3, 20), (17, 8), (22, 16), (40, 5), (36, 14), (42, 17), (20, 28)],
}
POOLS = {
    202: [(30, 14, 8, 2), (14, 18, 8, 2)],
    203: [(14, 22, 6, 3)],
    204: [(23, 35, 7, 6), (3, 14, 5, 4)],
    205: [(27, 25, 6, 3)],
    207: [(14, 24, 8, 12)],
    209: [(21, 15, 4, 4)],
    210: [(12, 21, 8, 3)],
    211: [(7, 5, 6, 5), (25, 12, 4, 3), (28, 22, 6, 4)],
}


def rect(x, y, width, height):
    return {(i, j) for i in range(x, x+width) for j in range(y, y+height)}


def edge(cells, x, y, tile):
    """Choose a facing from a 3x3 metatile family, at eight tiles per row."""
    column = 0 if (x-1, y) not in cells else 2 if (x+1, y) not in cells else 1
    row = 0 if (x, y-1) not in cells else 2 if (x, y+1) not in cells else 1
    return tile + row * 8 + column


def nearby(points):
    return points | {q for p in points for q in neighbors(p)}


def make(n, layouts):
    m = json.loads((ROOT / f'data/maps/FireOpalRoute{n}/map.json').read_bytes())
    layout = layouts[m['layout']]
    w, h = layout['width'], layout['height']
    path = ROOT / layout['blockdata_filepath']
    old = struct.unpack(f'<{w*h}H', path.read_bytes())
    points = rect(0, 0, w, h)
    inner = rect(1, 1, w-2, h-2)
    tiles = {p: old[p[1]*w+p[0]] for p in points}
    gates = {p for p in points-inner if passable(tiles[p])}
    objects = {(o['x'], o['y']) for o in m['object_events']}
    signs = {(o['x'], o['y']) for o in m['bg_events'] if o['type'] == 'sign'}
    hidden = {(o['x'], o['y']) for o in m['bg_events'] if o['type'] == 'hidden_item'}
    events = objects | signs | hidden
    coast = n in (206, 209)
    forest = n in (204, 207, 211)
    snow = n in (203, 210)
    floor = 0x3124 if coast else 0x3121 if n == 201 else 0x3001
    for p in inner:
        tiles[p] = floor

    center, main = set(), set()
    for i, line in enumerate(TRAILS[n]):
        for a, b in zip(line, line[1:]):
            part = set(segment(a, b))
            center.update(part)
            if not i:
                main.update(part)
    assert not center & signs, (n, center & signs)
    road = (nearby(center) | {(x+i, y+j) for x, y in main for i in (-1, 1) for j in (-1, 1)}) & inner
    reserved = road | nearby(events) | nearby(gates)
    allowed = inner - reserved
    base = 0x31D0 if n == 201 or snow else 0x3118
    edges = road | gates if snow else road
    for x, y in road:
        tiles[x, y] = edge(edges, x, y, base)
    for p in signs:
        tiles[p] = 0x3403

    def paint(cells, tile):
        for p in cells:
            tiles[p] = tile

    # Contour the shore using native wet sand and foam caps.
    if coast:
        profile = [(1, 24), (7, 24), (12, 27), (19, 27), (24, 23), (30, 23), (38, 26), (44, 29), (51, 29), (56, 25)] if n == 206 else [
            (1, 21), (2, 21), (7, 26), (15, 26), (21, 24), (26, 24), (32, 20), (35, 20), (40, 25), (42, 25)]
        shoreline = {}
        for a, b in zip(profile, profile[1:]):
            shoreline.update(segment(a, b))
        for x, y in shoreline.items():
            sea = rect(x, y, 1, h-1-y)
            assert not sea & reserved, (n, x, y)
            paint(sea, 0x1570)
            tiles[x, y] = 0x152D if shoreline.get(x-1, y) > y else 0x152B if shoreline.get(x+1, y) > y else 0x152C

    ridges = set()
    for x, y, rx, ry in RIDGES.get(n, []):
        # Larger mesas bulge into the trail in short, uneven benches.
        bevel = max(2, min(rx, ry)//2)
        cells = {(a, b) for a, b in allowed
                 if abs(a-x) <= rx and abs(b-y) <= ry and abs(a-x)+abs(b-y) <= rx+ry-bevel}
        if max(rx, ry) >= 6 and n != 212:
            for a, b in nearby(cells) & allowed:
                if (a == x-rx-1 or a == x+rx+1) and y-ry//2 <= b < y+ry//2:
                    cells.add((a, b))
                if b == y+ry+1 and x-rx//2 <= a <= x+rx//2:
                    cells.add((a, b))
        cells = {p for p in cells if sum(q in cells for q in neighbors(p)) >= 2}
        ridges.update(cells)
    if ridges:
        # Extend the edge facings to the map boundary, carrying the
        # plateau across adjoining landforms instead of doubling seams.
        ridge_top = ridges | {p for p in points-inner if tiles[p] == 0x471}
        for x, y in ridge_top & inner:
            tiles[x, y] = edge(ridge_top, x, y, 0x468)
        for x, y in nearby(ridge_top) & allowed - ridge_top:
            if (x-1, y) in ridge_top and (x+1, y) in ridge_top:
                tiles[x, y] = 0x4E0
        for x, y, width in SHELVES[n]:
            if all(tiles[a, y] == 0x471 for a in range(x, x+width)):
                for i in range(width):
                    tiles[x+i, y] = 0x47B if i == 0 else 0x47D if i == width-1 else 0x47C
    if n == 208:
        # Natural glass exposed to the west of the landmark sign.
        for x, y, width in [(3, 15, 4), (21, 15, 4), (34, 6, 4), (35, 28, 5)]:
            for i in range(width):
                q = x-i//2, y+i
                if tiles[q] == 0x471:
                    tiles[q] = 0x5E7
        tiles[5, 13] = 0x4E0
    if n == 212:
        for x, y, width, height in [(14, 11, 9, 4), (15, 25, 5, 3)]:
            corners = {
                (x, y): 0x71F, (x+width-1, y): 0x71E,
                (x, y+height-1): 0x725, (x+width-1, y+height-1): 0x724,
            }
            for a, b in rect(x, y, width, height):
                assert not passable(tiles[a, b])
                tiles[a, b] = corners.get((a, b), 0x6BD if (a+2*b)%5 == 0 else 0x733)
    for x, y, width, height in POOLS.get(n, []):
        pool = rect(x, y, width, height)
        for a, b in pool:
            assert (a, b) not in events and ((a, b) not in road or n == 207), (n, a, b)
            tile = edge(pool, a, b, 0x1588)
            tiles[a, b] = 0x1570 if tile == 0x1591 else tile
    if n == 207:
        # The previous crossing used Acro Bike rails. Give the span
        # a full deck at trail elevation so trainers can cross on foot.
        deck = rect(14, 30, 8, 3)
        for x, y in deck:
            tiles[x, y] = edge(deck, x, y, 0x31AA)
    if n == 202:
        for x, y, width in [(14, 3, 11), (31, 9, 7), (33, 25, 8), (12, 26, 6), (40, 5, 6), (42, 21, 8)]:
            for i in range(width):
                if (x+i, y) in allowed:
                    tiles[x+i, y] = 0x548 if i == 0 else 0x54A if i == width-1 else 0x549

    # Allocate the exact existing tall/long-grass count across planting
    # sites, growing from the centers out. Orchard rows have square ends.
    grass = 0x3015 if forest else 0x300D
    count = old.count(grass)
    assert count > 0, (n, 'Expected existing encounter tiles')

    def score(p):
        a, b = p
        return min(max(abs(a-x)/rx, abs(b-y)/ry) if n == 202 else ((a-x)/rx)**2+((b-y)/ry)**2
                   for x, y, rx, ry in FIELDS[n])

    candidates = [p for p in allowed if tiles[p] == floor]
    fields = set(sorted(candidates, key=lambda p:(score(p), p))[:count])
    paint(fields, grass)
    if coast:
        paint({p for p in nearby(fields) & allowed if tiles[p] == floor}, 0x3001)

    # Plant complete tree stamps in overlapping belts. Use local palm
    # crowns along the littoral, the native pine tiles on mountain routes.
    for x, y, rx, ry in GROVES.get(n, []):
        for b in range(y-ry, y+ry, 3):
            for a in range(x-rx+(b//3)%2, x+rx, 2):
                if ((a+0.5-x)/rx)**2+((b+1-y)/ry)**2 > 1:
                    continue
                stamp = rect(a, b, 2, 3)
                if stamp <= allowed and all(tiles[p] in (floor, 0x3001) for p in stamp):
                    if coast:
                        paint({p for p in nearby(stamp) & allowed if tiles[p] == floor}, 0x3001)
                    for i, v in enumerate(PALM if coast and (b > 7 or a%3) else TREE):
                        tiles[a+i%2, b+i//2] = v

    if coast:
        # Keep a green upper bank beneath the palms, sweeping down to
        # the shallows as the dune paths merge with the beach.
        shore = {(x, y) for x, y in inner if tiles[x, y] == floor and y >= shoreline[x]-6}
        paint({p for p in inner-shore if tiles[p] == floor}, 0x3001)
        sand = road | shore
        edges = sand | gates
        for x, y in road-signs:
            tiles[x, y] = edge(edges, x, y, 0x3118)
        for x, y in shore:
            if (x, y-1) not in shore and (x, y-1) not in road:
                tiles[x, y] = edge(sand, x, y, 0x3118)

    # The snowfield grows denser away from the switchbacks.
    if snow:
        for x, y in [(10, 3), (12, 6), (4, 17), (28, 12), (30, 15), (19, 24), (15, 41),
                    (25, 40), (29, 33), (8, 46), (5, 36), (10, 29), (21, 37), (27, 25),
                    (20, 3), (23, 6), (14, 24), (7, 37), (9, 37), (16, 11), (24, 44)]:
            stamp = rect(x, y, 2, 3)
            if stamp <= allowed and all(tiles[p] == floor for p in stamp):
                for i, v in enumerate(TREE):
                    tiles[x+i%2, y+i//2] = v

    # Undergrowth and drifts accumulate in the lee of the woods and crags.
    shade = nearby({p for p in inner if not passable(tiles[p])})
    if snow or forest or n in (205, 208, 212):
        paint({p for p in shade & allowed if tiles[p] == floor and (3*p[0]+p[1])%5}, 0x301C)

    # Local detail around clearings and forks.
    for x, y in sorted(allowed):
        if tiles[x, y] != floor:
            continue
        k = (13*x+7*y+3*x*y+n)%43
        if n == 201 and k < 2:
            tiles[x, y] = 0x35E3
        elif coast and k == 0:
            tiles[x, y] = 0x313E
        elif not coast and n != 201:
            if (forest or n in (202, 205)) and k < 4:
                tiles[x, y] = 0x3004 if k < 2 else 0x301C
            elif (snow or n in (208, 212)) and k == 1:
                tiles[x, y] = 0x4E0
            elif k < 6:
                tiles[x, y] = 0x301C

    for x, y in FLOWERS.get(n, []):
        for i, j in [(0, 0), (0, 1), (1, 1), (2, 0), (-1, 2)]:
            p = x+i, y+j
            if p in allowed and tiles[p] in (0x3001, 0x301C):
                tiles[p] = 0x3004
    if n == 202:
        for x, y, length in [(15, 2, 9), (42, 3, 4), (16, 27, 6), (32, 26, 8), (43, 23, 6), (43, 25, 6)]:
            paint({p for p in rect(x, y, length, 1) & allowed if tiles[p] in (0x3001, 0x301C)}, 0x3004)
    if n == 201:
        for x, y in [(19, 15), (22, 17), (18, 18), (23, 20), (22, 20), (17, 23), (14, 26), (11, 28), (24, 34)]:
            if (x, y) in allowed and tiles[x, y] == floor:
                tiles[x, y] = 0x35E3
    assert all(tiles[p] == 0x3403 for p in signs)
    assert all(passable(tiles[p]) for p in objects)

    def flatten():
        return [tiles[i%w, i//w] for i in range(w*h)]

    result = flatten()
    seen = reachable(result, w, h, min(gates), objects)
    assert gates <= seen and center <= seen|objects and fields <= seen and hidden <= seen, (
        n, gates-seen, center-seen-objects, fields-seen, hidden-seen)
    assert all(any(q in seen for q in neighbors(p)) for p in events)
    # Seal pockets inaccessible from the route with the current NPC positions.
    for p in inner-seen-objects:
        if passable(tiles[p]):
            tiles[p] = 0x4C7 if forest or coast or n == 202 else 0x471
    result = flatten()
    assert result.count(grass) == count
    print(f'Route {n}: {len(seen)} reachable, {count} grass, {sum(a != b for a, b in zip(result, old))} tiles changed')
    return path, struct.pack(f'<{w*h}H', *result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    layouts = {x['id']:x for x in json.loads((ROOT/'data/layouts/layouts.json').read_bytes())['layouts']}
    if args.apply and not __debug__:
        parser.error("Run without -O to keep map safety checks active")
    results = dict(make(n, layouts) for n in TRAILS)
    if args.apply:
        for path, data in results.items():
            if path.read_bytes() != data:
                path.write_bytes(data)
