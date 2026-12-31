"""Read Fire Opal layouts and composite their 8x8 tiles in map order."""

from functools import lru_cache
from pathlib import Path
import re
import struct

from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[1]


def words(path):
    data = path.read_bytes()
    return struct.unpack(f"<{len(data) // 2}H", data)


@lru_cache(None)
def tileset(kind, symbol):
    folder = re.sub(r"(?<=[a-z])(?=[A-Z])", "_", symbol.removeprefix("gTileset_")).lower()
    directory = ROOT / "data/tilesets" / kind / folder
    # These sets share tile indices across walking connections. Only colors vary.
    atlas = directory.with_name("fire_opal_plaza") if symbol in {
        "gTileset_FireOpalCoast", "gTileset_FireOpalCanyon",
        "gTileset_FireOpalHighland", "gTileset_FireOpalVolcanic",
    } else directory
    with Image.open(atlas / "tiles.png") as image:
        assert image.mode == "P", directory
        tiles = [
            image.crop((x, y, x + 8, y + 8)).tobytes()
            for y in range(0, image.height, 8)
            for x in range(0, image.width, 8)
        ]
    colors = []
    for index in range(16):
        rows = (directory / "palettes" / f"{index:02}.pal").read_text().splitlines()
        colors.append([tuple(map(int, line.split())) for line in rows[3:19]])
    return tiles, colors, words(atlas / "metatiles.bin")


@lru_cache(None)
def block(primary, secondary, number):
    sets = tileset("primary", primary), tileset("secondary", secondary)
    group, index = divmod(number, 512)
    layers = sets[group][2]
    image = Image.new("RGB", (16, 16))
    for j, ref in enumerate(layers[index * 8:index * 8 + 8]):
        bank, tile = divmod(ref & 0x3ff, 512)
        # Petalburg lab roof references unused slots beneath opaque roof tiles.
        if tile >= len(sets[bank][0]) and j < 4:
            upper = layers[index * 8 + j + 4] & 0x3ff
            assert all(sets[upper // 512][0][upper % 512]), (secondary, number)
            continue
        pixels = sets[bank][0][tile]
        palette = ref >> 12
        colors = sets[palette >= 6][1][palette]
        for y in range(8):
            for x in range(8):
                u = 7 - x if ref & 0x400 else x
                v = 7 - y if ref & 0x800 else y
                color = pixels[v * 8 + u] & 15
                if j < 4 or color:
                    image.putpixel((x + j % 2 * 8, y + j % 4 // 2 * 8), colors[color])
    return image


def render(layout):
    width, height = layout["width"], layout["height"]
    data = words(ROOT / layout["blockdata_filepath"])
    assert len(data) == width * height, layout["name"]
    image = Image.new("RGB", (width * 16, height * 16))
    for i, value in enumerate(data):
        tile = block(layout["primary_tileset"], layout["secondary_tileset"], value & 0x3ff)
        image.paste(tile, (i % width * 16, i // width * 16))
    return image


@lru_cache(None)
def font(size, bold=False):
    for family in ("OpenSans", "DejaVuSans"):
        weight = "-Bold" if bold else ("-Regular" if family == "OpenSans" else "")
        try:
            return ImageFont.truetype(f"{family}{weight}.ttf", size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def town_name(name):
    town = name.split("_")[0].removeprefix("FireOpal")
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", town)
