from pathlib import Path
import argparse
import hashlib
from PIL import Image, ImageSequence
from collections import Counter

EXPECTED = "c0819f816d3e26afe0b9535e8da242c79389aeabcce705c96125b80f02049c13"
ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "src/data/title_screen_fire_opal_animation.h"

def words(data):
    assert len(data) % 2 == 0
    return [data[i] | (data[i+1] << 8) for i in range(0,len(data),2)]

def format_values(values, width=16):
    return "\n".join("    "+", ".join(f"0x{x:04X}" for x in values[i:i+width])+"," for i in range(0,len(values),width))

def convert(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError("This is not the exact uploaded Hellfire0raptor GIF.")
    with Image.open(path) as im:
        frames = [f.convert("RGBA") for f in ImageSequence.Iterator(im)]
    assert len(frames)==88 and all(f.size==(110,110) for f in frames)
    freq = Counter(p[:3] for f in frames for p in f.getdata() if p[3])
    colors = [c for c,n in freq.most_common(15)]
    remap = {c: 1+min(range(len(colors)), key=lambda i: sum((a-b)**2 for a,b in zip(c,colors[i]))) for c in freq}
    def rgb555(c):
        return (c[0]>>3)|((c[1]>>3)<<5)|((c[2]>>3)<<10)
    # 104 x 80 crop; fixed tile slots, transparent tile 0.
    unique=[]; indices=[]; lookup={}
    for f in frames:
        px=f.load()
        assert all(not px[x,y][3] for y in range(110) for x in range(110) if x>=104 or y<32)
        data=bytearray(32)
        for ty in range(10):
            for tx in range(13):
                for y in range(8):
                    for x in range(0,8,2):
                        def at(dx):
                            yy=32+ty*8+y
                            p=px[tx*8+x+dx,yy] if yy<110 else (0,0,0,0)
                            return remap[p[:3]] if p[3] else 0
                        data.append(at(0)|(at(1)<<4))
        b=bytes(data)
        if b not in lookup:
            lookup[b]=len(unique); unique.append(b)
        indices.append(lookup[b])
    tilemap=[0xD000]*640
    # Starts at x=128,y=72, to x=232,y=152.
    for y in range(10):
        for x in range(13):
            tilemap[(9+y)*32+16+x]=0xD000|1+y*13+x
    out=["// Generated locally from Skeledirge animation by Hellfire0raptor.",
         "// https://www.deviantart.com/hellfire0raptor/art/Skeledirge-Gen-5-style-animated-sprite-956066648",
         "// Verify artist reuse permission before redistributing this generated file.",
         "#define FIRE_OPAL_ANIMATED_TITLE_AVAILABLE 1",
         "static const u16 sFireOpalMascotPalette[16] = {",
         format_values([0]+[rgb555(c) for c in colors]), "};",
         "static const u16 sFireOpalMascotMap[640] = {",format_values(tilemap),"};",
         f"static const u8 sFireOpalMascotOrder[{len(indices)}] = {{",format_values(indices),"};",
         f"static const u16 sFireOpalMascotFrames[{len(unique)}][2096] = {{"]
    for data in unique:
        assert len(data)==4192
        out.extend(["{",format_values(words(data)),"},"])
    out.append("};")
    return "\n".join(out)+"\n",len(unique)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Install the exact uploaded Skeledirge animated title GIF locally.")
    parser.add_argument("gif",type=Path)
    parser.add_argument("--check",action="store_true",help="Validate without writing any files.")
    a=parser.parse_args()
    header,n=convert(a.gif)
    if not a.check:
        if not TARGET.exists():
            raise SystemExit("Update Fire Opal to the animation-support commit first.")
        TARGET.write_text(header,encoding="ascii",newline="\n")
    print(f"Validated 88 animation frames ({n} unique); 4bpp GBA tiles, 15 visible colors.")
    if not a.check:
        print(f"Installed {TARGET}. Rebuild ROM; do not publish generated artwork without permission.")
