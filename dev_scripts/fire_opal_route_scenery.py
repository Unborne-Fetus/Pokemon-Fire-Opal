"""Art-directed route ground pockets and native trail/shore edge cleanup."""
from pathlib import Path
import argparse
import json
import struct
import subprocess

from fire_opal_route_surface_polish import PRIMARY, ROOT, STYLE, words

BASE = "80ec1cb628118cd2e3544bc1e685f080fc6bec0f"

# One authored pair of geographic focal points per route, with elongated
# footprints where the land follows a canyon, treeline, crest, or beach.
PLAN = {
    201: ((10, 18, 5, 3), (23, 39, 4, 4)),
    202: ((19, 17, 6, 3), (39, 8, 6, 2)),
    203: ((16, 16, 5, 3), (22, 41, 5, 3)),
    204: ((19, 12, 4, 3), (14, 33, 5, 4)),
    205: ((18, 16, 6, 3), (42, 14, 6, 3)),
    206: ((10, 22, 7, 3), (42, 23, 6, 3)),
    207: ((14, 19, 4, 4), (18, 37, 5, 3)),
    208: ((21, 17, 5, 4), (33, 24, 5, 3)),
    209: ((9, 20, 5, 3), (30, 19, 7, 3)),
    210: ((9, 30, 5, 4), (22, 17, 5, 3)),
    211: ((20, 13, 6, 3), (32, 21, 6, 3)),
    212: ((20, 13, 5, 4), (14, 25, 5, 4)),
}

TRAIL = (0x1d0, 0x1d1, 0x1d2, 0x1d8, 0x1d9, 0x1da, 0x1e0, 0x1e1, 0x1e2)
SAND = (0x118, 0x119, 0x11a, 0x120, 0x121, 0x122, 0x128, 0x129, 0x12a)
ROCK = {0x468, 0x469, 0x46a, 0x470, 0x471, 0x472, 0x478, 0x479, 0x47a, 0x47b, 0x47c, 0x489}
WATER = {0x123, 0x125, 0x12b, 0x12c, 0x12d, 0x170}


def edged(cells, x, y, family):
    left, right = (x - 1, y) in cells, (x + 1, y) in cells
    up, down = (x, y - 1) in cells, (x, y + 1) in cells
    col = 0 if not left and right else 2 if left and not right else 1
    row = 0 if not up and down else 2 if up and not down else 1
    return family[row * 3 + col]


def polish(n, md, w, h, old, attrs):
    result = list(old)
    at = lambda x, y: y * w + x
    ix = lambda x, y: old[at(x, y)] & 0x3ff
    all_points = {(x, y) for y in range(h) for x in range(w)}
    events = {(e['x'], e['y']) for k in ('object_events', 'bg_events', 'coord_events', 'warp_events')
              for e in (md.get(k) or [])}
    safe = {(x, y) for x, y in all_points if 3 <= x < w - 3 and 3 <= y < h - 3
            and all(abs(x - a) + abs(y - b) > 2 for a, b in events)}
    neighbors = lambda x,y: ((x - 1,y),(x + 1,y),(x,y - 1),(x,y + 1))
    def put(p, k):
        i = at(*p)
        if p in safe and k < len(attrs) and ix(*p) < len(attrs) and attrs[k] == attrs[ix(*p)]:
            result[i] = (old[i] & 0xfc00) | k

    base, spot, *_ = STYLE[n]
    # Keep the previous pass's visual detail only where it joins a larger composition.
    for p in safe:
        if ix(*p) == spot:
            put(p, base)

    if n in (201, 206, 209):
        # Native edge graphics follow the contiguous route shoreline; preserve
        # every sea cell and derive the correct convex cap at isolated crests.
        sea = {p for p in all_points if ix(*p) in WATER}
        for x, y in sea & safe:
            up, left, right = (x,y-1) in sea, (x-1,y) in sea, (x+1,y) in sea
            k = (0x12c if left == right else (0x12b if left else 0x12d)) if not up else (
                0x125 if not left else 0x123 if not right else 0x170)
            put((x,y), k)
        # Foot-of-cliff fans on the desert dry sand. The two beach
        # routes use only the contiguous shore edge pass above.
        if n == 201:
            canyon = {(x,y) for ax,ay,rx,ry in PLAN[n] for x,y in safe
                      if ((x-ax)/rx)**2 + ((y-ay)/ry)**2 <= 1 and ix(x,y) == 0x121}
            for x,y in canyon:
                if sum(q in canyon for q in neighbors(x,y)) >= 2:
                    put((x,y),edged(canyon,x,y,TRAIL))
    else:
        # Ground ligatures between an existing trail and selected turnout.
        trail = {p for p in all_points if ix(*p) in TRAIL}
        sand = {p for p in all_points if ix(*p) in SAND}
        floor = {(x,y) for x,y in safe if ix(x,y) in (1,0x1c)}
        for ax, ay, rx, ry in PLAN[n]:
            pocket = {(x,y) for x,y in floor
                      if ((x-ax)/rx)**2 + ((y-ay)/ry)**2 <= 1}
            # The strongest scenic turnout is the patch of intended terrain
            # already abutting a real trail; do not invent a second road.
            joined = {p for p in pocket if any(q in trail for q in neighbors(*p))}
            turns = joined | {p for p in pocket if sum(q in joined for q in neighbors(*p)) >= 2}
            for p in turns:
                trail.add(p)
            # Remaining continuous interior becomes a rounded substrate
            # pocket, with native scalloped edges blending into grass/snow.
            sand |= {p for p in pocket-turns if sum(q in pocket for q in neighbors(*p)) >= 2
                     and not any(q in trail for q in neighbors(*p))}
        for x,y in trail & safe:
            if ix(x,y) in TRAIL or (x,y) in floor:
                # Keep seams inspired by native tile family at trail/sand
                # boundaries; do not insert a grass cap against a wall.
                if any(old[at(*q)] in ROCK or ix(*q) in WATER for q in neighbors(x,y)):
                    continue
                put((x,y),edged(trail,x,y,TRAIL))
        for x,y in sand & safe:
            if (x,y) in floor:
                # Woodland sand islands can read as a disconnected trail.
                # Use the native darker grass as shaded moss in this grove.
                put((x,y),0x01c if n == 211 else edged(sand,x,y,SAND))

    if n == 212:
        # Taper the lava corners with native Mt Chimney shore-color tiles
        # and give the molten interior clear ember streaks. Only the existing
        # nonwalkable lava tiles can be touched (no expansion of the basin).
        rim = {(18,12):0x31f, (20,12):0x31e, (18,14):0x325, (20,14):0x324,
               (19,12):0x333, (18,13):0x333, (20,13):0x333, (19,14):0x333}
        for p,k in rim.items():
            assert old[at(*p)] & 0xc00 and ix(*p) in (0x21c,0x2bd)
            put(p,k)

    for i,(before,after) in enumerate(zip(old,result)):
        assert before & 0xfc00 == after & 0xfc00
        if before != after:
            assert (i%w,i//w) in safe
            assert attrs[before & 1023] == attrs[after & 1023]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    layouts = {v['id']: v for v in json.loads((ROOT/'data/layouts/layouts.json').read_bytes())['layouts']}
    pending = {}
    for n in PLAN:
        name = f'FireOpalRoute{n}'
        md = json.loads((ROOT/'data/maps'/name/'map.json').read_bytes())
        l = layouts[md['layout']]
        p = ROOT/l['blockdata_filepath']
        baseline = subprocess.check_output(['git','show', BASE+':'+p.relative_to(ROOT).as_posix()],cwd=ROOT)
        original = words(baseline)
        attrs = words((ROOT/'data/tilesets/primary'/PRIMARY[l['primary_tileset']]/'metatile_attributes.bin').read_bytes())
        if n == 212:
            assert l['secondary_tileset'] == 'gTileset_Lavaridge'
            attrs += words((ROOT/'data/tilesets/secondary/lavaridge/metatile_attributes.bin').read_bytes())
        result = polish(n,md,l['width'],l['height'],original,attrs)
        count = sum(a != b for a,b in zip(original,result))
        print(f'{name}: {count} composed terrain and edge changes')
        if count:
            payload = struct.pack(f'<{len(result)}H',*result)
            if args.apply and p.read_bytes() not in (baseline,payload):
                parser.error(f"{name} differs from the known baseline; refusing to overwrite newer work")
            pending[p] = payload
    if args.apply:
        for p,data in pending.items():
            p.write_bytes(data)


if __name__ == '__main__':
    main()
