from pathlib import Path
from PIL import Image, ImageDraw
import json,struct
r=Path(__file__).resolve().parents[1];L=r/"data/layouts";M=r/"data/maps"
names=json.loads((M/"map_groups.json").read_text(encoding="utf-8"))["gMapGroup_FireOpal"];ls={x["id"]:x for x in json.loads((L/"layouts.json").read_text(encoding="utf-8"))["layouts"]}
def words(p):
    b=p.read_bytes();return struct.unpack("<"+"H"*(len(b)//2),b)
def palettes(d):
    return [[tuple(map(int,x.split())) for x in (d/"palettes"/f"{i:02}.pal").read_text().splitlines()[3:19]] for i in range(16)]
def readtiles(d):
    im=Image.open(d/"tiles.png");assert im.mode=="P",(d,im.mode);w,h=im.size
    return [list(im.crop((x,y,x+8,y+8)).tobytes()) for y in range(0,h,8) for x in range(0,w,8)]
general=r/"data/tilesets/primary/general";primary=readtiles(general);pmet=words(general/"metatiles.bin");pp=palettes(general)
syms={"Petalburg":"petalburg","Lavaridge":"lavaridge","Mauville":"mauville","Fallarbor":"fallarbor","Rustboro":"rustboro","Lilycove":"lilycove","Slateport":"slateport","Fortree":"fortree","EverGrande":"ever_grande"}
out=r/"fire-opal-map-previews";out.mkdir(exist_ok=True)
sheet=Image.new("RGB",(5*205,6*195),(27,34,41));draw=ImageDraw.Draw(sheet)
outdoor_names=['FireOpalBahiaDorada', 'FireOpalCiudadCantera', 'FireOpalCiudadEspiga', 'FireOpalCiudadNeblina', 'FireOpalCiudadObsidia', 'FireOpalIslaCobriza', 'FireOpalIslaCorona', 'FireOpalIslaLaurel', 'FireOpalOasisLucero', 'FireOpalPasoVentoso', 'FireOpalPuebloCandela', 'FireOpalPuertoEstela', 'FireOpalPuertoVigia', 'FireOpalRoute201', 'FireOpalRoute202', 'FireOpalRoute203', 'FireOpalRoute204', 'FireOpalRoute205', 'FireOpalRoute206', 'FireOpalRoute207', 'FireOpalRoute208', 'FireOpalRoute209', 'FireOpalRoute210', 'FireOpalRoute211', 'FireOpalRoute212', 'FireOpalSierraNival']
assert set(outdoor_names)<=set(names)
for i,n in enumerate(n for n in names if n in outdoor_names):
    m=json.loads((M/n/"map.json").read_text(encoding="utf-8"));l=ls[m["layout"]];w,h=l["width"],l["height"];sec=r/"data/tilesets/secondary"/syms[l["secondary_tileset"].removeprefix("gTileset_")]
    pri_dir=r/"data/tilesets/primary"/{"gTileset_General":"general","gTileset_FireOpalHighland":"fire_opal_highland","gTileset_FireOpalCanyon":"fire_opal_canyon","gTileset_FireOpalCoast":"fire_opal_coast","gTileset_FireOpalVolcanic":"fire_opal_volcanic"}[l["primary_tileset"]]
    primary=readtiles(pri_dir);pmet=words(pri_dir/"metatiles.bin");pp=palettes(pri_dir)
    second=readtiles(sec);smet=words(sec/"metatiles.bin");pal=pp[:6]+palettes(sec)[6:];cache={}
    def render(k):
        if k in cache:return cache[k]
        met=pmet[k*8:k*8+8] if k<512 else smet[(k-512)*8:(k-512)*8+8]
        im=Image.new("RGB",(16,16))
        for j,t in enumerate(met):
            tid=t&1023;pixels=(primary[tid] if tid<len(primary) else [0]*64) if tid<512 else (second[tid-512] if tid-512<len(second) else [0]*64);p=pal[(t>>12)&15]
            for y in range(8):
                for x in range(8):
                    v=pixels[(7-y if t&2048 else y)*8+(7-x if t&1024 else x)]
                    if j<4 or v:im.putpixel(((j%2)*8+x,((j%4)//2)*8+y),p[v&15])
        cache[k]=im;return im
    a=words(r/l["blockdata_filepath"]);assert len(a)==w*h
    im=Image.new("RGB",(w*16,h*16))
    for j,v in enumerate(a):im.paste(render(v&1023),((j%w)*16,(j//w)*16))
    im.save(out/(n+".png"))
    thumb=im.copy();thumb.thumbnail((193,166),Image.Resampling.NEAREST);x=(i%5)*205;y=(i//5)*195
    sheet.paste(thumb,(x+(205-thumb.width)//2,y+19));draw.text((x+5,y+2),n.removeprefix("FireOpal"),fill="white")
sheet.save(out/"RegionOverview.png")
route_sheet=Image.new("RGB",(3*240,4*200),(27,34,41))
route_draw=ImageDraw.Draw(route_sheet)
for i,n in enumerate(range(201,213)):
    im=Image.open(out/f"FireOpalRoute{n}.png")
    im.thumbnail((225,175),Image.Resampling.NEAREST)
    x=(i%3)*240;y=(i//3)*200
    route_sheet.paste(im,(x+(240-im.width)//2,y+20))
    route_draw.text((x+8,y+3),f"Route {n}",fill="white")
route_sheet.save(out/"RouteOverview.png")
print("PREVIEW_OK",len(list(out.glob("FireOpal*.png"))),"outdoor map renders",out)
