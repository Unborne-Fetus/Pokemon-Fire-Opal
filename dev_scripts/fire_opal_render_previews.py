"""Render all Fire Opal exteriors and two atlas sheets with Pillow 10.1+."""
import json

from PIL import Image, ImageDraw
from fire_opal_tiles import ROOT, font, render, town_name

OUT = ROOT / "fire-opal-map-previews"
INK, PAPER, CORAL, JADE = "#101c29", "#fff4de", "#ff9662", "#79dcc8"


def sheet(title, sections, maps):
    width, pad = 2600, 64
    board = Image.new("RGB", (width, 4800), INK)
    draw = ImageDraw.Draw(board)
    total = sum(len(row) for _, rows in sections for row in rows)

    def label(x, y, text, size, color=PAPER, bold=True, anchor="lm"):
        draw.text((x, y), text, font=font(size, bold), fill=color, anchor=anchor)

    label(pad, 55, "F I R E   O P A L", 26, CORAL)
    label(pad - 3, 127, title, 68)
    label(width - pad, 78, f"{total} maps", 34, anchor="rm")
    label(width - pad, 135, "Baja   /   Mainland Mexico   /   Caribbean", 24, JADE, False, "rm")
    y = 200
    for heading, rows in sections:
        draw.line((pad, y, width-pad, y), fill="#3e5063", width=2)
        draw.line((pad, y, pad+75, y), fill=CORAL, width=5)
        label(pad, y+46, heading, 34)
        y += 99
        for row in rows:
            # Use the same scale across each row so relative map sizes are clear.
            gap = 36
            ratio = min((width-2*pad-gap*(len(row)-1)) / sum(maps[n].width for n in row),
                        640 / max(maps[n].height for n in row))
            images = [maps[n].resize((round(maps[n].width*ratio), round(maps[n].height*ratio)),
                                     Image.Resampling.NEAREST) for n in row]
            height = max(im.height for im in images)
            x = (width - sum(im.width for im in images) - (len(row)-1)*gap)//2
            for n, im in zip(row, images):
                board.paste(im, (x, y + (height-im.height)//2))
                label(x+im.width//2, y+height+31, town_name(n).replace("Route", "Route "), 24, anchor="mm")
                x += im.width + gap
            y += height + 93
    assert y <= board.height
    return board.crop((0, 0, width, y))


def main():
    OUT.mkdir(exist_ok=True)
    folder = ROOT / "data/maps"
    names = json.loads((folder / "map_groups.json").read_bytes())["gMapGroup_FireOpal"]
    layouts = json.loads((ROOT / "data/layouts/layouts.json").read_bytes())["layouts"]
    lookup = {layout["id"]: layout for layout in layouts}
    maps = {}
    for name in names:
        info = json.loads((folder / name / "map.json").read_bytes())
        if info["map_type"] == "MAP_TYPE_INDOOR":
            continue
        maps[name] = render(lookup[info["layout"]])
        maps[name].save(OUT / (name + ".png"))

    towns = [n for n in maps if not n.startswith(("FireOpalRoute", "FireOpalIsla"))]
    islands = ["FireOpalIsla" + n for n in ("Cobriza", "Laurel", "Corona")]
    routes = [f"FireOpalRoute{i}" for i in range(201, 213)]
    assert sorted(towns + islands + routes) == sorted(maps)
    settlement_rows = [towns[:5], towns[5:10], towns[10:] + islands]
    route_rows = [routes[i:i+4] for i in range(0, len(routes), 4)]
    section = ("Routes 201–212", route_rows)
    sheet("Outdoor atlas", [("Towns, cities and islands", settlement_rows), section], maps).save(OUT / "RegionOverview.png")
    sheet("Route atlas", [section], maps).save(OUT / "RouteOverview.png")
    print(f"Rendered {len(maps)} outdoor maps and two sheets in {OUT}")


if __name__ == "__main__":
    main()
