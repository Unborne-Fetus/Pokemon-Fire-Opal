from pathlib import Path
import json,struct,collections,random,re,shutil,tempfile
root=Path(r"C:\ROM Hacks\Pokemon-Fire-Opal")
def load(p):return json.loads((root/p).read_text(encoding="utf-8"))
def save(p,j):(root/p).write_text(json.dumps(j,indent=2)+"\n",encoding="utf-8")
def snake(s):return re.sub(r"(?<=[a-z])(?=[A-Z])","_",s).upper()
# Keep existing group order and layout/section numeric slots to minimize churn.
# internal, display, geographic inspiration, progression role, x,y, biome, map type
s=[
("PuebloCandela","PUEBLO CANDELA","Cabo San Lucas","Start",2,6,"coast","town"),
("Route201","ROUTE 201","Baja peninsula","Main route",2,5,"desert","route"),
("OasisLucero","OASIS LUCERO","Mulege","Gym 1",2,4,"desert","town"),
("Route202","ROUTE 202","Sinaloa foothills","Main route",7,4,"plains","route"),
("CiudadEspiga","CIUDAD ESPIGA","Guasave","Gym 2",6,4,"plains","city"),
("Route203","ROUTE 203","Sierra Madre Occidental","Main route",8,5,"highland","route"),
("SierraNival","SIERRA NIVAL","Durango","Gym 3",8,4,"highland","city"),
("Route204","ROUTE 204","Nayarit coast","Main route",8,7,"forest","route"),
("CiudadNeblina","CIUDAD NEBLINA","Tepic","Gym 4",8,6,"forest","city"),
("Route205","ROUTE 205","Pacific coast","Main route",9,8,"coast","route"),
("PuertoCaliza","PUERTO CALIZA","Manzanillo (provisional)","Gym 5",8,8,"coast","city"),
("Route206","ROUTE 206","Pacific lowlands","Main route",11,8,"coast","route"),
("BahiaDorada","BAHIA DORADA","Acapulco","Gym 6",10,8,"coast","city"),
("Route207","ROUTE 207","Southern lowlands","Main route",12,7,"forest","route"),
("PasoVentoso","PASO VENTOSO","Arriaga","Story detour",12,8,"plains","town"),
("Route208","ROUTE 208","Central volcanic plateau","Main route",9,6,"highland","route"),
("PuertoEstela","PUERTO ESTELA","Progreso","Evil team encounter 1",12,6,"coast","city"),
("Route209","ROUTE 209","Baja coast","Optional branch",1,6,"coast","route"),
("Route210","ROUTE 210","Durango highlands","Optional branch",8,3,"highland","route"),
("Route211","ROUTE 211","Yucatan peninsula","Optional branch",13,6,"forest","route"),
("IslaCorona","ISLA CORONA","Dominican Republic","Pokemon League",20,5,"forest","city"),
("PuertoVigia","PUERTO VIGIA","Veracruz","Gym 7",10,6,"coast","city"),
("CiudadObsidia","CIUDAD OBSIDIA","Mexico City","Gym 8",9,5,"highland","city"),
("IslaCobriza","ISLA COBRIZA","Cuba","Final evil team encounter",17,4,"coast","town"),
("IslaLaurel","ISLA LAUREL","Jamaica","Box legendary",18,6,"forest","town"),
("Route212","ROUTE 212","Central volcanic foothills","Optional branch",9,4,"highland","route")]
names=["FireOpal"+x[0] for x in s]; ids=["MAP_"+snake(n) for n in names]; lids=["LAYOUT_"+snake(n) for n in names]; secs=["MAPSEC_"+snake(n) for n in names]
g=load("data/maps/map_groups.json");l=load("data/layouts/layouts.json");rs=load("src/data/region_map/region_map_sections.json")
old=g["gMapGroup_FireOpal"];assert len(old)==len(s)==26 and old[0]=="FireOpalPuebloBrasa"
oldids=["MAP_"+snake(n) for n in old];oldlids=["LAYOUT_"+snake(n) for n in old];oldsecs=["MAPSEC_"+snake(n) for n in old]
assert len(set(names))==26
# Land routes only. No fictitious land bridge between islands.
edges=[(0,1),(1,2),(4,3),(3,6),(6,5),(5,8),(8,7),(7,10),(10,9),(9,12),(12,11),(11,14),(14,13),(13,16),(21,15),(15,22),(0,17),(6,18),(16,19),(22,25)]
boats=[(2,4),(16,21),(21,23),(23,24),(24,20)]
adj=[{} for _ in s];ferries=[[] for _ in s]
for a,b in edges:
    dx=s[b][4]-s[a][4];dy=s[b][5]-s[a][5];assert abs(dx)+abs(dy)==1,(a,b)
    d={(1,0):"right",(-1,0):"left",(0,1):"down",(0,-1):"up"}
    assert d[dx,dy] not in adj[a] and d[-dx,-dy] not in adj[b]
    adj[a][d[dx,dy]]=b;adj[b][d[-dx,-dy]]=a
for a,b in boats:ferries[a].append(b);ferries[b].append(a)
# Backup only the previously generated region, and reject unexpected custom edits.
for n in old:
    m=load("data/maps/"+n+"/map.json")
    assert not any(m[k] for k in ("object_events","warp_events","coord_events","bg_events")),n
    assert (root/"data/maps"/n/"scripts.inc").read_text().strip()==n+"_MapScripts::\n\t.byte 0",n
    assert set(p.name for p in (root/"data/maps"/n).iterdir())=={"map.json","scripts.inc"},n
    assert set(p.name for p in (root/"data/layouts"/n).iterdir())=={"map.bin","border.bin"},n
for n in set(names)-set(old):
    assert not (root/"data/maps"/n).exists() and not (root/"data/layouts"/n).exists()
event=root/"data/event_scripts.s"; ev=event.read_text(); assert ev.count("@ Fire Opal region blockout")==1
header=root/"include/regions.h"; h=header.read_text();assert oldsecs[0] in h and oldsecs[-1] in h
backup=Path(tempfile.mkdtemp(prefix="fireopal-region-before-campaign-"))
for p in ["data/maps/map_groups.json","data/layouts/layouts.json","src/data/region_map/region_map_sections.json","include/regions.h","data/event_scripts.s","docs/design/fire-opal-region.md"]:
    d=backup/p;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/p,d)
for n in old:
    for p in ("data/maps","data/layouts"):shutil.copytree(root/p/n,backup/p/n)
W,H=32,28;cx,cy=16,14
GRASS=0x3001;TALL=0x300D;LONG=0x3015;SAND=0x3121;BEACH=0x3124;ROCK=0x0471;TREE=0x04C7
def blocks(i):
    biome=s[i][6];kind=s[i][7];base=SAND if biome=="desert" else BEACH if biome=="coast" else GRASS
    wall=ROCK if biome in ("desert","highland") else TREE
    a=[[base]*W for _ in range(H)];safe=set()
    def rect(x0,y0,x1,y1,v,protect=False):
        for y in range(y0,y1):
            for x in range(x0,x1):
                a[y][x]=v
                if protect:safe.add((x,y))
    rect(0,0,W,2,wall);rect(0,H-2,W,H,wall);rect(0,0,2,H,wall);rect(W-2,0,W,H,wall)
    rect(cx-4,cy-4,cx+5,cy+5,base,True)
    for d in adj[i]:
        if d=="up":rect(cx-2,0,cx+2,cy+1,base,True)
        if d=="down":rect(cx-2,cy,cx+2,H,base,True)
        if d=="left":rect(0,cy-2,cx+1,cy+2,base,True)
        if d=="right":rect(cx,cy-2,W,cy+2,base,True)
    rng=random.Random(32061+i)
    for j in range(12 if kind=="route" else 7):
        xx=rng.randrange(3,W-7);yy=rng.randrange(3,H-7);ww=rng.randrange(2,6);hh=rng.randrange(2,5)
        v=wall if j%3==0 else (LONG if biome=="forest" and j%2 else TALL) if biome in ("forest","plains","highland") else base
        for y in range(yy,yy+hh):
            for x in range(xx,xx+ww):
                if (x,y) not in safe:a[y][x]=v
    if biome=="coast":
        for y in range(3,H-3):
            for x in range(2,6):
                if (x,y) not in safe:a[y][x]=0x0570
    seen={(cx,cy)};q=collections.deque(seen)
    while q:
        x,y=q.popleft()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx,ny=x+dx,y+dy
            if 0<=nx<W and 0<=ny<H and (nx,ny) not in seen and not a[ny][nx]&0xC00:seen.add((nx,ny));q.append((nx,ny))
    for d in adj[i]:
        gate={"up":[(x,0) for x in range(cx-2,cx+2)],"down":[(x,H-1) for x in range(cx-2,cx+2)],"left":[(0,y) for y in range(cy-2,cy+2)],"right":[(W-1,y) for y in range(cy-2,cy+2)]}[d]
        assert all(p in seen for p in gate)
    for j in range(len(ferries[i])):assert (cx-2+j*4,cy-1) in seen
    return a,wall
terrain=[blocks(i) for i in range(26)]
# Graph verification includes ferry prototypes.
seen={0};q=collections.deque(seen)
while q:
    for j in list(adj[q[0]].values())+ferries[q[0]]:
        if j not in seen:seen.add(j);q.append(j)
    q.popleft()
assert len(seen)==26
# Rename only old generated directories that no longer have an intended ID.
for n in set(old)-set(names):
    shutil.rmtree(root/"data/maps"/n);shutil.rmtree(root/"data/layouts"/n)
for i,n in enumerate(names):
    md=root/"data/maps"/n;ld=root/"data/layouts"/n;md.mkdir(exist_ok=True);ld.mkdir(exist_ok=True)
    a,wall=terrain[i]
    (ld/"map.bin").write_bytes(struct.pack("<"+"H"*(W*H),*(v for row in a for v in row)))
    (ld/"border.bin").write_bytes(struct.pack("<4H",*(wall,)*4))
    # Update registries in one pass below to avoid ID collisions while replacing.
    scripts=n+"_MapScripts::\n\t.byte 0\n";objects=[]
    for j,d in enumerate(ferries[i]):
        label=n+"_Ferry"+str(j)
        objects.append({"graphics_id":"OBJ_EVENT_GFX_SAILOR","x":cx-2+j*4,"y":cy-2,"elevation":3,"movement_type":"MOVEMENT_TYPE_FACE_DOWN","movement_range_x":0,"movement_range_y":0,"trainer_type":"TRAINER_TYPE_NONE","trainer_sight_or_berry_tree_id":"0","script":label,"flag":"0"})
        dest=s[d][1].title()
        scripts+=f"\n{label}::\n\tlock\n\tfaceplayer\n\tmsgbox {label}_Text, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {label}_Cancel\n\tclosemessage\n\twarp {ids[d]}, {cx}, {cy}\n\twaitstate\n\trelease\n\tend\n\n{label}_Cancel:\n\trelease\n\tend\n\n{label}_Text:\n\t.string \"Sail to {dest}?$\"\n"
    m={"id":ids[i],"name":n,"layout":lids[i],"music":"MUS_LITTLEROOT" if s[i][7]=="town" else "MUS_ROUTE101","region":"REGION_HOENN","region_map_section":secs[i],"requires_flash":False,"weather":"WEATHER_SUNNY","map_type":{"town":"MAP_TYPE_TOWN","city":"MAP_TYPE_CITY","route":"MAP_TYPE_ROUTE"}[s[i][7]],"allow_cycling":True,"allow_escaping":False,"allow_running":True,"show_map_name":True,"battle_scene":"MAP_BATTLE_SCENE_NORMAL","connections":[{"map":ids[j],"offset":0,"direction":d} for d,j in adj[i].items()],"object_events":objects,"warp_events":[],"coord_events":[],"bg_events":[]}
    save("data/maps/"+n+"/map.json",m);(md/"scripts.inc").write_text(scripts,encoding="utf-8")
oldlookup={k:i for i,k in enumerate(oldlids)}
for j,v in enumerate(l["layouts"]):
    if v["id"] in oldlookup:
        i=oldlookup[v["id"]];n=names[i];l["layouts"][j]={**v,"id":lids[i],"name":n+"_Layout","border_filepath":"data/layouts/"+n+"/border.bin","blockdata_filepath":"data/layouts/"+n+"/map.bin"}
oldlookup={k:i for i,k in enumerate(oldsecs)}
for j,v in enumerate(rs["map_sections"]):
    if v["id"] in oldlookup:
        i=oldlookup[v["id"]];rs["map_sections"][j]={"id":secs[i],"name":s[i][1],"x":s[i][4],"y":s[i][5],"width":1,"height":1}
g["gMapGroup_FireOpal"]=names
save("data/maps/map_groups.json",g);save("data/layouts/layouts.json",l);save("src/data/region_map/region_map_sections.json",rs)
header.write_text(h.replace(oldsecs[0],secs[0]).replace(oldsecs[-1],secs[-1]))
event.write_text(ev.split("@ Fire Opal region blockout")[0].rstrip()+"\n\n@ Fire Opal region blockout\n"+"".join('\t.include "data/maps/'+n+'/scripts.inc"\n' for n in names))
order=[0,2,4,6,8,10,12,14,16,21,22,23,24,20]
doc="# Fire Opal campaign geography\n\nUser-defined Baja, mainland Mexico and Caribbean progression. Manzanillo is a provisional fifth gym; other inspirations follow the requested order. Location names are provisional; in-game names use ASCII pending character-map review.\n\n| Location | Inspiration | Role |\n|---|---|---|\n"+"\n".join("| "+s[i][1].title()+" | "+s[i][2]+" | "+s[i][3]+" |" for i in order)+"\n\n## Progression\n\nCandela - Route 201 - Lucero (G1) - ferry - Espiga (G2) - Route 202 - Nival (G3) - Route 203 - Neblina (G4) - Route 204 - Caliza (G5) - Route 205 - Dorada (G6) - Route 206 - Ventoso - Route 207 - Estela (evil team 1) - ferry - Vigia (G7) - Route 208 - Obsidia (G8) - back to Vigia - ferry - Cobriza (evil team finale) - ferry - Laurel (box legendary) - ferry - Corona (League).\n\nFour optional routes are attached to the main campaign. Five ferry links use temporary reciprocal sailor NPCs with direct coordinate warps. These have no story or badge locks yet; implement locks, boat visuals, dock maps, and proper port transitions later. The starting sequence is unchanged. All geography uses placeholder stock tiles; no gyms, story, encounters, legendary, League interiors or region map art yet. REGION_HOENN in map JSON is a build-filter compatibility setting; region section IDs identify REGION_FIRE_OPAL. The Hoenn town map fallback is not a Fire Opal map.\n\n## Map inventory\n\n| Internal map | Display name | Connections | Ferries |\n|---|---|---|---|\n"+"\n".join("| "+names[i]+" | "+s[i][1]+" | "+", ".join(d+": "+names[j] for d,j in adj[i].items())+" | "+", ".join(names[j] for j in ferries[i])+" |" for i in range(26))+"\n"
(root/"docs/design/fire-opal-region.md").write_text(doc)
print("CAMPAIGN_REBUILT",len(names),"maps",len(edges),"land links",len(boats),"ferry links",sum(map(len,ferries)),"sailors")
print("BACKUP",backup)
