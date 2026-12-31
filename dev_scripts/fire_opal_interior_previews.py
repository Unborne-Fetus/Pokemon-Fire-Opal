"""Render the Fire Opal interior atlas directly from the in-game tiles and layouts.

Run with Python 3.9+ and Pillow 10.1+. Static maps omit sprites and animations.
"""

import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw
from fire_opal_tiles import ROOT, font, render, town_name

MAPS = ROOT / "data/maps"
OUTPUT = ROOT / "fire-opal-map-previews/Interiors.png"


def atlas():
    group = json.loads((MAPS / "map_groups.json").read_bytes())["gMapGroup_FireOpal"]
    layouts = json.loads((ROOT / "data/layouts/layouts.json").read_bytes())["layouts"]
    lookup = {layout["id"]: layout for layout in layouts}
    maps = {}
    for name in group:
        data = json.loads((MAPS / name / "map.json").read_bytes())
        if data["map_type"] == "MAP_TYPE_INDOOR":
            maps[name] = render(lookup[data["layout"]])

    width, pad = 2048, 52
    ink, paper, coral, jade = "#101c29", "#fff4de", "#ff9662", "#79dcc8"
    board = Image.new("RGB", (width, 3500), ink)
    draw = ImageDraw.Draw(board)
    displayed = []

    def label(x, y, text, size, color=paper, bold=False, anchor="lm"):
        draw.text((x, y), text, font=font(size, bold), fill=color, anchor=anchor)

    def section(y, title, note):
        draw.line((pad, y, width - pad, y), fill="#3e5063", width=2)
        draw.line((pad, y, pad + 58, y), fill=coral, width=4)
        label(pad, y + 38, title, 30, bold=True)
        label(width - pad, y + 38, note, 19, jade, anchor="rm")
        return y + 73

    def row(y, names, captions=None, extras=None, pair=False):
        height = max(maps[n].height for n in names)
        for i, n in enumerate(names):
            x = pad + round((i + 0.5) * (width - pad * 2) / len(names))
            im = maps[n]
            board.paste(im, (x - im.width // 2, y + (height - im.height) // 2))
            displayed.append(n)
            if pair:
                upstairs = n.replace("_1F", "_2F")
                board.paste(maps[upstairs], (x - im.width // 2, y + height + 8))
                displayed.append(upstairs)
            baseline = y + height + (168 if pair else 0) + 23
            title = captions[i] if captions else town_name(n)
            label(x, baseline, title, 18, bold=True, anchor="mm")
            if extras:
                label(x, baseline + 25, extras[i], 17, jade, anchor="mm")
        return baseline + (65 if extras else 40)

    def ending(suffix):
        return [n for n in maps if n.endswith("_" + suffix)]

    label(pad, 49, "F I R E   O P A L", 22, coral, bold=True)
    label(pad - 3, 106, "Interior atlas", 56, bold=True)
    label(width - pad, 63, f"{len(maps)} maps", 28, bold=True, anchor="rm")
    label(width - pad, 110, "Native tiles   /   16 pixels per step", 20, jade, anchor="rm")

    y = section(166, "Gyms", "Badge order")
    y = row(y, ending("Gym"), extras=[
        "01   Ground", "02   Grass", "03   Ice", "04   Flying",
        "05   Rock", "06   Water", "07   Electric", "08   Steel",
    ])
    y = section(y, "Isla Corona", "League")
    y = row(y, [n for n in maps if "_League" in n],
            ["Lobby", "Chamber 1", "Chamber 2", "Chamber 3", "Chamber 4", "Champion"])
    y = section(y, "Field stations", "Research and Cipher facilities")
    y = row(y, ending("ResearchLab") + ending("CipherWarehouse") + ending("CipherHeadquarters"),
            extras=["Research lab", "Cipher warehouse", "Cipher headquarters"])
    y = section(y, "Pokémon Centers", "Healing desk above   /   Lounge below")
    centers = ending("PokemonCenter_1F")
    y = row(y, centers[:7], pair=True)
    y = row(y, centers[7:], pair=True)
    y = section(y, "Marts", "Retail floors")
    y = row(y, ending("Mart"))
    y = section(y, "Residences", "Homes across the region")
    homes = ending("Residence")
    y = row(y, homes[:6])
    y = row(y, homes[6:])
    assert sorted(displayed) == sorted(maps), "Interior coverage changed"
    assert y <= board.height
    return board.crop((0, 0, width, y))


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT
    path.parent.mkdir(exist_ok=True, parents=True)
    atlas().save(path)
    print(f"Rendered {path}")
