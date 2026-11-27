from pathlib import Path
import json,struct,random,collections,math,re,shutil,tempfile
ROOT=Path(r"C:\ROM Hacks\Pokemon-Fire-Opal")
def load(p):return json.loads(p.read_text(encoding="utf-8"))
def save(p,d):p.write_text(json.dumps(d,indent=2)+"\n",encoding="utf-8")
M=ROOT/"data/maps";L=ROOT/"data/layouts"
registry=load(L/"layouts.json");ls={x["id"]:x for x in registry["layouts"]}
names=load(M/"map_groups.json")["gMapGroup_FireOpal"];assert len(names)==26
maps={n:load(M/n/"map.json") for n in names};byid={v["id"]:n for n,v in maps.items()}
# Distinct map scales, palette-compatible native secondary sets, and terrain identities.
city={
"PuebloCandela":(40,34,"petalburg","coast","village"),
"OasisLucero":(42,36,"lavaridge","desert","oasis"),
"CiudadEspiga":(46,36,"mauville","farm","agricultural"),
"SierraNival":(44,40,"fallarbor","mountain","highland"),
"CiudadNeblina":(44,40,"mauville","forest","garden"),
"CiudadCantera":(50,42,"rustboro","mountain","plaza"),
"BahiaDorada":(48,38,"lilycove","coast","resort"),
"PasoVentoso":(40,34,"petalburg","farm","village"),
"PuertoEstela":(48,38,"slateport","coast","harbor"),
"PuertoVigia":(50,40,"slateport","coast","harbor"),
"CiudadObsidia":(56,46,"rustboro","mountain","capital"),
"IslaCobriza":(48,40,"lilycove","island","fort"),
"IslaLaurel":(46,44,"fortree","islandforest","sanctuary"),
"IslaCorona":(48,44,"ever_grande","island","league")}
route={
201:(32,54,"petalburg","desert"),202:(54,30,"mauville","farm"),
203:(34,58,"fallarbor","mountain"),204:(34,52,"fortree","forest"),
205:(56,32,"rustboro","mountain"),206:(58,32,"slateport","coast"),
207:(34,56,"fortree","forest"),208:(42,42,"rustboro","mountain"),
209:(44,32,"petalburg","coast"),210:(32,48,"fallarbor","mountain"),
211:(48,32,"fortree","forest"),212:(34,46,"lavaridge","mountain")}
cfg={}
for n in names:
    k=n.removeprefix("FireOpal")
    cfg[n]=city[k] if k in city else (*route[int(k[5:])],"route")
assert len(cfg)==26
secondary_symbol={"petalburg":"Petalburg","lavaridge":"Lavaridge","mauville":"Mauville","fallarbor":"Fallarbor","rustboro":"Rustboro","lilycove":"Lilycove","slateport":"Slateport","fortree":"Fortree","ever_grande":"EverGrande"}
def src(n,x,y,w,h):
    m=load(M/n/"map.json");l=ls[m["layout"]];W=l["width"];H=l["height"];a=struct.unpack("<"+"H"*(W*H),(ROOT/l["blockdata_filepath"]).read_bytes())
    assert x>=0 and y>=0 and x+w<=W and y+h<=H
    return [list(a[(y+j)*W+x:(y+j)*W+x+w]) for j in range(h)]
# Extract only architecture footprints from original compatible tilesets, never original map layouts.
homes={
"petalburg":src("LittlerootTown",2,4,5,5),
"lavaridge":src("LavaridgeTown",12,11,6,5),
"mauville":src("MauvilleCity",31,11,5,4),
"fallarbor":src("FallarborTown",5,14,4,4),
"rustboro":src("RustboroCity",31,15,5,5),
"lilycove":src("LilycoveCity",35,3,4,4),
"slateport":src("SlateportCity",4,16,4,4),
"fortree":src("FortreeCity",10,11,5,3),
"ever_grande":src("SlateportCity",18,16,4,4)}
center=src("SlateportCity",18,16,4,4)
mart=src("SlateportCity",12,23,4,4)
gym=src("MossdeepCity",35,5,6,5)
lab=src("LittlerootTown",4,12,6,5)
harbor=src("SlateportCity",25,8,7,5)
lilyharbor=src("LilycoveCity",9,28,7,5)
league=src("EverGrandeCity",15,1,7,5)
# All primary metatiles used below are known native terrain or copied native blocks.
GRASS=0x3001;TALL=0x300D;LONG=0x3015;SAND=0x3121;BEACH=0x3124
PATH=0x31D9;STONE=0x3111;FLOWER=0x3004;WATER=0x1570
TREE=[[0x05D4,0x05D5],[0x05DC,0x05DD],[0x05E4,0x05E5]]
ROCK=[[0x0470,0x0471,0x0472],[0x0478,0x0479,0x047A]]
def solid(v):return (v&~0xC00)|0x400
def passable(v):return not (v&0xC00)
def align(v):return v//2
def gate(w,h,d):
    return {"up":(w//2,0),"down":(w//2,h-1),"left":(0,h//2),"right":(w-1,h//2)}[d]
def connected(a,W,H,origin,blocked=()):
    blocked=set(blocked);seen={origin};q=collections.deque([origin])
    while q:
        x,y=q.popleft()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            p=x+dx,y+dy
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and p not in blocked and passable(a[p[1]][p[0]]):
                seen.add(p);q.append(p)
    return seen
def produce(n,index):
    W,H,sec,biome,style=cfg[n];cx,cy=W//2,H//2; rng=random.Random(78231+index*111)
    dirs={c["direction"] for c in maps[n]["connections"]}
    base=SAND if biome=="desert" else BEACH if biome in ("coast","island") else GRASS
    road=(SAND if biome=="desert" else PATH if style in ("village","garden","route","sanctuary","oasis") else (0x32BB if sec=="rustboro" else STONE))
    wall=0x0471 if biome in ("mountain","desert") else 0x04C7
    a=[[base]*W for _ in range(H)]; protected=set();buildings=[];features=[]
    def rect(x0,y0,x1,y1,v,protect=False):
        for y in range(max(0,y0),min(H,y1)):
            for x in range(max(0,x0),min(W,x1)):
                a[y][x]=v
                if protect:protected.add((x,y))
    def brush(x,y,r,v):
        rect(x-r,y-r,x+r+1,y+r+1,v,True)
    def line(points,r=1,v=road):
        for (x,y),(xx,yy) in zip(points,points[1:]):
            # orthogonal, no diagonal holes
            while x!=xx:
                brush(x,y,r,v);x+=1 if xx>x else -1
            while y!=yy:
                brush(x,y,r,v);y+=1 if yy>y else -1
            brush(x,y,r,v)
    def patch(x,y,rx,ry,v):
        for yy in range(max(2,y-ry),min(H-2,y+ry+1)):
            for xx in range(max(2,x-rx),min(W-2,x+rx+1)):
                if ((xx-x)/max(1,rx))**2+((yy-y)/max(1,ry))**2<=1 and (xx,yy) not in protected:a[yy][xx]=v
    def stamp(x,y,p,building=False):
        h=len(p);w=len(p[0])
        if x<2 or y<2 or x+w>W-2 or y+h>H-2:return False
        if any((xx,yy) in protected or not passable(a[yy][xx]) for yy in range(y,y+h) for xx in range(x,x+w)):return False
        for j,row in enumerate(p):
            for i,v in enumerate(row):a[y+j][x+i]=solid(v);protected.add((x+i,y+j))
        if building:buildings.append((x,y,w,h))
        return True
    # Natural outer rim, physically closed except declared gates. Water is blocked until Surf is integrated.
    rim=WATER if biome.startswith("island") else wall
    rect(0,0,W,2,rim);rect(0,H-2,W,H,rim);rect(0,0,2,H,rim);rect(W-2,0,W,H,rim)
    if biome.startswith("island"):
        for y in range(2,H-2):
            depth=3+int(2*math.cos(y*.29))
            rect(2,y,2+depth,y+1,WATER);rect(W-2-depth,y,W-2,y+1,WATER)
        for x in range(2,W-2):
            depth=2+int(1.6*math.sin(x*.33))
            rect(x,2,x+1,2+depth,WATER);rect(x,H-2-depth,x+1,H-2,WATER)
    elif biome=="coast":
        # Use the non-gate-facing shoreline; preserve the land approach.
        side="down" if "down" not in dirs else "left" if "left" not in dirs else "right"
        if side=="down":
            for x in range(2,W-2):
                depth=5+int(2*math.sin(x*.2))
                rect(x,H-depth,x+1,H,WATER)
        elif side=="left":
            for y in range(2,H-2):rect(0,y,5+int(2*math.sin(y*.25)),y+1,WATER)
        else:
            for y in range(2,H-2):rect(W-5-int(2*math.sin(y*.25)),y,W,y+1,WATER)
    # Gate corridors have 4 tiles across and explicit center-aligned offset.
    # Offset gate path bends prevent each route being a straight cross.
    brush(cx,cy,2,road)
    for d in sorted(dirs):
        gx,gy=gate(W,H,d)
        if d in ("up","down"):
            sy=1 if d=="up" else -1
            bend=cx+(rng.choice([-1,1])*rng.randint(4,8) if style=="route" else 0)
            line([(gx,gy),(gx,gy+sy*5),(bend,gy+sy*5),(bend,cy),(cx,cy)],1 if style=="route" else 2)
            rect(cx-2,0 if d=="up" else H-2,cx+2,2 if d=="up" else H,road,True)
        else:
            sx=1 if d=="left" else -1
            bend=cy+(rng.choice([-1,1])*rng.randint(4,7) if style=="route" else 0)
            line([(gx,gy),(gx+sx*5,gy),(gx+sx*5,bend),(cx,bend),(cx,cy)],1 if style=="route" else 2)
            rect(0 if d=="left" else W-2,cy-2,2 if d=="left" else W,cy+2,road,True)
    if style=="route":
        # Side loops and overlooks, with two connected approaches to grass pockets.
        for side in (-1,1):
            x=max(6,min(W-7,cx+side*(W//4)));y=max(6,min(H-7,cy+side*(H//5)))
            line([(cx,cy),(x,cy),(x,y),(cx,y),(cx,cy)],1)
        for j in range(10):
            x=rng.randint(5,W-6);y=rng.randint(5,H-6)
            if biome not in ("desert","coast"):patch(x,y,rng.randint(2,5),rng.randint(2,4),LONG if biome=="forest" else TALL)
            elif biome=="desert":patch(x,y,3,2,GRASS)
        for j in range(85):
            x=rng.randint(2,W-5);y=rng.randint(2,H-5)
            stamp(x,y,ROCK if biome in ("desert","mountain") else TREE)
        features.append("bending trail, connected side loops, natural terrain pockets")
    else:
        # Central plaza with access spokes; individual cities differ in district arrangement.
        px=5 if style in ("capital","plaza","league","harbor") else 4
        py=4 if style in ("capital","plaza","league") else 3
        rect(cx-px,cy-py,cx+px+1,cy+py+1,road,True)
        # Broad streets reach 4 neighborhoods; not all maps use a rigid grid.
        for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
            xx=cx+sx*(W//4);yy=cy+sy*(H//4)
            if style=="capital":line([(cx,cy),(xx,cy),(xx,yy),(cx,yy),(cx,cy)],1)
            elif style in ("harbor","resort","fort"):line([(cx,cy),(xx,cy),(xx,yy)],1)
            else:line([(cx,cy),(cx,yy),(xx,yy)],1)
        # Architectural lots: specific landmark first, then service and housing shells.
        gymcity=n in ["FireOpalOasisLucero","FireOpalCiudadEspiga","FireOpalSierraNival","FireOpalCiudadNeblina","FireOpalCiudadCantera","FireOpalBahiaDorada","FireOpalPuertoVigia","FireOpalCiudadObsidia"]
        lots=[(cx-8,3),(cx+6,4),(3,4),(W-10,4),(3,cy-7),(W-10,cy-7),(3,H-10),(W-10,H-10),(cx-9,H-9),(cx+5,H-9)]
        # Choose a free footprint with a reachable approach. All shells are intentionally sealed.
        def place(p,label):
            ww=len(p[0]);hh=len(p)
            candidates=lots+[(x,y) for y in range(3,H-hh-2,2) for x in range(3,W-ww-2,2)]
            for x,y in candidates:
                if y+hh>=H-2:continue
                if stamp(x,y,p,True):
                    # connect exterior front to public street; avoid other buildings.
                    door=(x+ww//2,y+hh)
                    for xx in range(max(2,door[0]-1),min(W-2,door[0]+2)):
                        if passable(a[door[1]][xx]):a[door[1]][xx]=road;protected.add((xx,door[1]))
                    features.append(label)
                    return True
            return False
        if style=="league":place(league,"league facade")
        elif style=="sanctuary":
            # Sacred clearing: no fake urban district, concentric flower gardens around arena.
            for dx,dy in ((-8,0),(8,0),(0,-8),(0,8)):patch(cx+dx,cy+dy,3,2,FLOWER)
            features.append("legendary clearing")
        elif n=="FireOpalPuebloCandela":place(lab,"research lab facade")
        elif style in ("harbor","fort"):place(harbor if sec=="slateport" else lilyharbor,"harbor headquarters facade")
        if gymcity:assert place(gym,"gym facade"),n
        if style!="sanctuary":
            assert place(center,"Pokemon Center facade"),n
            if style not in ("village","league"):place(mart,"shop facade")
            for j in range(7 if style=="capital" else 5 if style in ("plaza","harbor","resort") else 3):
                if not place(homes[sec],"house"):break
        if style=="oasis":patch(cx+9,cy+4,4,3,WATER);features.append("oasis pool")
        if style=="agricultural":
            for xx in (5,W-8):
                for yy in range(6,H-6,3):patch(xx,yy,2,1,TALL)
            features.append("crop rows")
        if style in ("garden","plaza","capital","village"):
            for x,y in ((cx-8,cy+5),(cx+8,cy-5),(cx-8,cy-5),(cx+8,cy+5)):patch(x,y,3,2,FLOWER)
            features.append("flower courts")
        for j in range(48 if style!="sanctuary" else 120):
            x=rng.randint(2,W-5);y=rng.randint(2,H-5)
            stamp(x,y,ROCK if biome=="mountain" and j%3==0 else TREE)
    # Reserve an open plaza landing and accessible ferry positions after decoration.
    # Keep the exact center open for coordinate warps, and put NPCs in an adjacent row.
    rect(cx-3,cy-2,cx+4,cy+3,road,True)
    objs=maps[n]["object_events"]
    for j,o in enumerate(objs):
        assert o["graphics_id"]=="OBJ_EVENT_GFX_SAILOR",n
        o["x"]=cx-2+j*4;o["y"]=cy-2;o["elevation"]=3
    positions={(o["x"],o["y"]) for o in objs}
    seen=connected(a,W,H,(cx,cy),positions)
    for d in dirs:
        points=[(x,0 if d=="up" else H-1) for x in range(cx-2,cx+2)] if d in ("up","down") else [(0 if d=="left" else W-1,y) for y in range(cy-2,cy+2)]
        assert all(p in seen for p in points),(n,d)
    for x,y in positions:assert (x,y+1) in seen,(n,x,y)
    # A valid border is not a path; all open edge cells must be part of a declared gate.
    for x in range(W):
        for y,d in ((0,"up"),(H-1,"down")):
            if passable(a[y][x]):assert d in dirs and abs(x-cx)<=2,(n,x,y)
    for y in range(H):
        for x,d in ((0,"left"),(W-1,"right")):
            if passable(a[y][x]):assert d in dirs and abs(y-cy)<=2,(n,x,y)
    # Verify every referenced metatile actually exists in the chosen tileset pair.
    count=(ROOT/"data/tilesets/secondary"/sec/"metatiles.bin").stat().st_size//16
    def valid(v):return (v&1023)<512 or (v&1023)-512<count
    assert all(valid(v) for row in a for v in row),(n,sec,[(hex(v),) for row in a for v in row if not valid(v)][:8])
    assert valid(rim)
    return a,rim,features,len(seen),buildings
# Generate entirely in memory first; no files changed if assertions fail.
results={n:produce(n,i) for i,n in enumerate(names)}
for n,m in maps.items():
    W,H,*_=cfg[n]
    for c in m["connections"]:
        dest=byid[c["map"]];w,h,*_=cfg[dest]
        c["offset"]=(W//2-w//2) if c["direction"] in ("up","down") else (H//2-h//2)
    if m["object_events"]:
        # existing ferry scripts use direct warps; preserve dialogue and update only target coords.
        p=M/n/"scripts.inc";s=p.read_text(encoding="utf-8")
        def fix(match):
            target=byid[match.group(1)];w,h,*_=cfg[target]
            return f"warp {match.group(1)}, {w//2}, {h//2}"
        maps[n]["_script"]=re.sub(r"warp (MAP_FIRE_OPAL_[A-Z0-9_]+), \d+, \d+",fix,s)
op={"up":"down","down":"up","left":"right","right":"left"}
for n,m in maps.items():
    for c in m["connections"]:
        assert any(d["map"]==m["id"] and d["direction"]==op[c["direction"]] and d["offset"]==-c["offset"] for d in maps[byid[c["map"]]]["connections"])
# Local source backup before writing.
backup=Path(tempfile.mkdtemp(prefix="fireopal-pre-polish-"))
for p in [L/"layouts.json",ROOT/"docs/design/fire-opal-region.md"]:
    q=backup/p.relative_to(ROOT);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for n in names:
    for p in [M/n,L/n]:shutil.copytree(p,backup/p.relative_to(ROOT))
for n,m in maps.items():
    W,H,sec,biome,style=cfg[n];a,rim,features,reachable,bld=results[n];l=ls[m["layout"]]
    l.update(width=W,height=H,primary_tileset="gTileset_General",secondary_tileset="gTileset_"+secondary_symbol[sec])
    p=L/n/"map.bin";p.write_bytes(struct.pack("<"+"H"*(W*H),*(v for row in a for v in row)));(L/n/"border.bin").write_bytes(struct.pack("<4H",rim,rim,rim,rim))
    if "_script" in m:(M/n/"scripts.inc").write_text(m.pop("_script"),encoding="utf-8")
    save(M/n/"map.json",m)
    print(n,W,H,sec,"buildings",len(bld),"reachable",reachable)
save(L/"layouts.json",registry)
doc=ROOT/"docs/design/fire-opal-region.md";s=doc.read_text(encoding="utf-8")
s+="\n## Outdoor layout polish\n\nVariable-size maps now use native stock-compatible architectural facades, distinct terrain styles, winding routes, side loops, public plazas and individually selected secondary tilesets. All building doors are deliberately sealed until interiors are implemented. Snow and custom Mexico-inspired tiles remain future art passes because the local checkout lacks the registered custom assets. Ferry NPCs remain temporary and use coordinate warps, with landings updated for new dimensions.\n\n| Map | Size | Tileset | Outdoor features |\n|---|---|---|---|\n"+"\n".join("| "+n+" | "+str(cfg[n][0])+"x"+str(cfg[n][1])+" | "+cfg[n][2]+" | "+", ".join(dict.fromkeys(results[n][2]))+" |" for n in names)+"\n"
doc.write_text(s,encoding="utf-8")
print("POLISH_OK",len(names),"maps",sum(cfg[n][0]*cfg[n][1] for n in names),"blocks",sum(len(v[4]) for v in results.values()),"facades")
print("BACKUP",backup)
