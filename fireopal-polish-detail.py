from pathlib import Path
import json,struct,collections,shutil,tempfile
r=Path(r"C:\ROM Hacks\Pokemon-Fire-Opal");mroot=r/"data/maps";lroot=r/"data/layouts"
names=json.loads((mroot/"map_groups.json").read_text(encoding="utf-8"))["gMapGroup_FireOpal"]
sections={a["id"]:a["name"].title() for a in json.loads((r/"src/data/region_map/region_map_sections.json").read_text(encoding="utf-8"))["map_sections"]}
ls={a["id"]:a for a in json.loads((lroot/"layouts.json").read_text(encoding="utf-8"))["layouts"]}
maps={n:json.loads((mroot/n/"map.json").read_text(encoding="utf-8")) for n in names};byid={a["id"]:a for a in maps.values()}
desc={
"PuebloCandela":"Peninsula's southern tip.",
"OasisLucero":"Oasis town. Gym 1.",
"CiudadEspiga":"Harvest fields. Gym 2.",
"SierraNival":"Highland city. Gym 3.",
"CiudadNeblina":"Mountain gardens. Gym 4.",
"CiudadCantera":"Historic stone plazas. Gym 5.",
"BahiaDorada":"Golden coast. Gym 6.",
"PasoVentoso":"Windswept southern pass.",
"PuertoEstela":"Northern gulf harbor.",
"PuertoVigia":"Eastern harbor. Gym 7.",
"CiudadObsidia":"Regional capital. Gym 8.",
"IslaCobriza":"Caribbean island.",
"IslaLaurel":"A quiet forest sanctuary.",
"IslaCorona":"The Pokemon League."}
water=0x1570;stone=0x3111;grass=0x3001;sign=0x3403
terrain={0x3001,0x300D,0x3015,0x3121,0x3124,0x31D9,0x3111,0x32BB,0x3004,0x1570,0x04C7,0x0471,0x05D4,0x05D5,0x05DC,0x05DD,0x05E4,0x05E5,0x0470,0x0472,0x0478,0x0479,0x047A}
def walk(v):return not v&0xC00
def bfs(a,start,blocked=set()):
    H=len(a);W=len(a[0]);seen={start:None};q=collections.deque([start])
    while q:
        x,y=q.popleft()
        for p in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and p not in blocked and walk(a[p[1]][p[0]]):seen[p]=(x,y);q.append(p)
    return seen
def path(seen,p):
    while p is not None:
        yield p;p=seen[p]
newdata={};docks=0;edges=0;signs=0
for n,m in maps.items():
    l=ls[m["layout"]];W,H=l["width"],l["height"];cx,cy=W//2,H//2
    p=lroot/n/"map.bin";v=struct.unpack("<"+"H"*(W*H),p.read_bytes());a=[list(v[y*W:(y+1)*W]) for y in range(H)]
    scripts=(mroot/n/"scripts.inc").read_text(encoding="utf-8");assert not m["bg_events"] and "_Wayfinding" not in scripts,n
    dirs={c["direction"] for c in m["connections"]};objs=m["object_events"];shore=None
    # Place ferry quays away from land connection edges. Pick a terrain-only footprint,
    # preserve all architecture, and connect it using an existing walkable path.
    if objs:
        seen=bfs(a,(cx,cy));choices=[]
        for side in ["down","right","left","up"]:
            if side in dirs:continue
            limit=W if side in ("up","down") else H
            for k in range(7,limit-7):
                # u along coast, d inward from boundary. 6 wide and 7 deep.
                def xy(u,d):
                    return (u,H-1-d) if side=="down" else (u,d) if side=="up" else (W-1-d,u) if side=="right" else (d,u)
                footprint=[xy(u,d) for u in range(k-3,k+4) for d in range(0,7)]
                if not all(a[y][x] in terrain for x,y in footprint):continue
                mouth=xy(k,7)
                if mouth not in seen:continue
                wet=sum(a[y][x]==water for x,y in footprint)
                choices.append((wet, -abs(k-limit//2),side,k,mouth))
        if choices:
            wet,_,side,k,mouth=max(choices)
            def xy(u,d):
                return (u,H-1-d) if side=="down" else (u,d) if side=="up" else (W-1-d,u) if side=="right" else (d,u)
            # Water at the outer edge, sandy frontage, paved wharf accessible from inland.
            for u in range(k-3,k+4):
                for d in range(0,7):
                    x,y=xy(u,d);a[y][x]=water if d<2 else 0x3124 if d==2 else stone
            for x,y in path(seen,mouth):a[y][x]=stone
            for j,o in enumerate(objs):
                x,y=xy(k-1+2*j,4);o["x"]=x;o["y"]=y;o["movement_type"]={"down":"MOVEMENT_TYPE_FACE_UP","up":"MOVEMENT_TYPE_FACE_DOWN","left":"MOVEMENT_TYPE_FACE_RIGHT","right":"MOVEMENT_TYPE_FACE_LEFT"}[side]
            shore=(side,k);docks+=1
    # Give contiguous grass paths and plazas their native edge and corner graphics.
    families={0x31D9:(0x1D0,0x1D1,0x1D2,0x1D8,0x1D9,0x1DA,0x1E0,0x1E1,0x1E2),0x3111:(0x100,0x101,0x102,0x110,0x111,0x112,0x118,0x119,0x11A)}
    # The gray stone family is not a reliable 3x3 sequence (0x118 is sand).
    # Use only the known grass-path family; retain coherent stone paving.
    original=[row[:] for row in a]
    f=families[0x31D9]
    for y in range(1,H-1):
        for x in range(1,W-1):
            if original[y][x]!=0x31D9:continue
            left=original[y][x-1]==0x31D9;right=original[y][x+1]==0x31D9
            up=original[y-1][x]==0x31D9;down=original[y+1][x]==0x31D9
            col=0 if not left and right else 2 if left and not right else 1
            row=0 if not up and down else 2 if up and not down else 1
            tile=0x3000|f[row*3+col]
            if tile!=a[y][x]:a[y][x]=tile;edges+=1
    blocked={(o["x"],o["y"]) for o in objs};seen=bfs(a,(cx,cy),blocked)
    # Signpost near the central path, not on the route's exit lanes or ferry landing.
    targets=[]
    for y in range(max(3,cy-7),min(H-3,cy+8)):
        for x in range(max(3,cx-9),min(W-3,cx+10)):
            if (x,y) in blocked or (x,y)==(cx,cy) or x==cx or y==cy:continue
            if a[y][x] not in (grass,0x3124,0x3121,0x3004):continue
            if (x,y+1) in seen:targets.append((abs(x-cx)+abs(y-cy),x,y))
    if not targets:
        for y in range(3,H-3):
            for x in range(3,W-3):
                if (x,y) not in blocked and (x,y+1) in seen and a[y][x] in (grass,0x3124,0x3121,0x3004):targets.append((abs(x-cx)+abs(y-cy),x,y))
    # Verify candidate sign placement never blocks an exit or NPC approach.
    chosen=None
    for _,x,y in sorted(targets):
        nextseen=bfs(a,(cx,cy),blocked|{(x,y)})
        gates=[(xx,0 if d=="up" else H-1) for d in dirs if d in ("up","down") for xx in range(cx-2,cx+2)]+[(0 if d=="left" else W-1,yy) for d in dirs if d in ("left","right") for yy in range(cy-2,cy+2)]
        if not all(g in nextseen for g in gates):continue
        if not all(any((o["x"]+dx,o["y"]+dy) in nextseen for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]) for o in objs):continue
        chosen=(x,y);break
    if chosen:
        x,y=chosen;a[y][x]=sign
        label=n+"_Wayfinding";lines=[sections[m["region_map_section"]]]
        short=n.removeprefix("FireOpal")
        if short in desc:lines.append(desc[short])
        for c in m["connections"]:
            lines.append(c["direction"].title()+": "+sections[byid[c["map"]]["region_map_section"]])
        if objs:lines.append("Ferries at the quay." if shore else "Ferry service available.")
        # Pokemon text commands: paginate after every second line, no non-ASCII glyphs.
        body=lines[0]
        for i,t in enumerate(lines[1:],1):body+=("\\n" if i%2 else "\\p")+t
        scripts+=f'\n{label}::\n\tmsgbox {label}_Text, MSGBOX_SIGN\n\tend\n\n{label}_Text:\n\t.string "{body}$"\n'
        m["bg_events"].append({"type":"sign","x":x,"y":y,"elevation":0,"player_facing_dir":"BG_EVENT_PLAYER_FACING_ANY","script":label});signs+=1
    seen=bfs(a,(cx,cy),blocked)
    for d in dirs:
        gates=[(xx,0 if d=="up" else H-1) for xx in range(cx-2,cx+2)] if d in ("up","down") else [(0 if d=="left" else W-1,yy) for yy in range(cy-2,cy+2)]
        assert all(q in seen for q in gates),(n,d)
    for o in objs:assert any((o["x"]+dx,o["y"]+dy) in seen for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]),(n,o)
    # Outer boundary remains blocked except declared gates.
    for x in range(W):
        assert not walk(a[0][x]) or ("up" in dirs and abs(x-cx)<=2)
        assert not walk(a[H-1][x]) or ("down" in dirs and abs(x-cx)<=2)
    for y in range(H):
        assert not walk(a[y][0]) or ("left" in dirs and abs(y-cy)<=2)
        assert not walk(a[y][W-1]) or ("right" in dirs and abs(y-cy)<=2)
    newdata[n]=(a,scripts)
backup=Path(tempfile.mkdtemp(prefix="fireopal-detail-backup-"))
for n,m in maps.items():
    for p in [mroot/n/"map.json",mroot/n/"scripts.inc",lroot/n/"map.bin"]:
        q=backup/p.relative_to(r);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    a,s=newdata[n];v=[v for row in a for v in row];(lroot/n/"map.bin").write_bytes(struct.pack("<"+"H"*len(v),*v))
    (mroot/n/"map.json").write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8");(mroot/n/"scripts.inc").write_text(s,encoding="utf-8")
doc=r/"docs/design/fire-opal-region.md";s=doc.read_text(encoding="utf-8");(backup/"docs").mkdir();shutil.copy2(doc,backup/"docs/fire-opal-region.md")
doc.write_text(s+f"\nDetail pass: {signs} wayfinding signs, {docks} ferry maps with waterfront quays, {edges} native path edge/corner replacements. Ferry return warps remain in central plazas; event gates, boat animation, interiors and Surf are still pending.\n",encoding="utf-8")
print("DETAIL_PASS_OK",signs,"signs",docks,"quays",edges,"path edge tiles")
print("BACKUP",backup)
