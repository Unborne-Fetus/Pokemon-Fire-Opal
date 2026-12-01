"""Hand-planned outdoor route terrain pass. Run from the repository root."""
from pathlib import Path
import argparse, collections, json, math, shutil, struct, tempfile
R=Path('.')
M=R/'data/maps'; L=R/'data/layouts'
GRASS=0x3001; TALL=0x300D; LONG=0x3015; SAND=0x3121; BEACH=0x3124; TRAIL=0x31D9; WATER=0x1570; SIGN=0x3403
TREE=((0x5D4,0x5D5),(0x5DC,0x5DD),(0x5E4,0x5E5))
# Main path, optional branch paths, terrain formations, encounter patches, and event anchors.
# Coordinates are individually authored; no seeded random scatter or common hub.
DESIGNS={
201:dict(biome='desert',main=[(16,53),(16,48),(23,43),(22,36),(12,31),(10,24),(20,18),(19,10),(16,5),(16,0)],branches=[[(12,31),(6,34),(6,43),(16,48)],[(10,24),(6,19),(7,12)]], formations=[(6,7,5,6),(26,13,5,9),(5,27,3,5),(26,29,4,5),(17,39,4,5),(6,49,4,3)],grass=[(9,40,3,4),(23,23,4,3),(9,10,4,3),(24,47,4,3)],events=[(18,46),(17,31),(7,12),(12,26)]),
202:dict(biome='farm',main=[(0,15),(7,15),(12,10),(23,10),(28,15),(37,15),(44,20),(49,15),(53,15)],branches=[[(12,10),(12,5),(34,5),(37,15)],[(28,15),(27,24),(39,24),(44,20)],[(27,24),(18,24)]],formations=[(5,5,4,3),(5,25,4,3),(17,17,4,3),(40,5,5,3),(49,7,3,4),(47,26,4,2)],grass=[(19,7,5,1),(19,13,5,1),(24,20,5,1),(35,19,5,1),(35,27,5,1),(44,11,4,1)],events=[(7,17),(28,14),(18,24),(12,8)]),
203:dict(biome='mountain',main=[(17,0),(17,6),(25,12),(25,19),(9,23),(9,31),(24,37),(24,44),(17,51),(17,57)],branches=[[(25,19),(29,24),(28,31),(24,37)],[(9,31),(5,37),(6,45)]],formations=[(6,7,5,5),(17,14,6,5),(5,16,3,6),(20,27,7,4),(7,49,5,5),(28,50,4,5),(29,5,3,4)],grass=[(12,11,4,3),(28,15,3,3),(14,32,4,3),(12,47,4,3),(6,43,3,4)],events=[(20,8),(25,24),(6,45),(9,27)]),
204:dict(biome='forest',main=[(17,0),(17,5),(10,11),(10,19),(21,24),(24,32),(17,39),(17,51)],branches=[[(10,11),(23,10),(26,17),(21,24)],[(24,32),(9,34),(6,41),(17,44)],[(9,34),(5,28)]],formations=[(5,5,4,5),(29,6,3,5),(17,16,4,5),(5,22,3,5),(28,25,4,5),(13,28,3,3),(29,43,4,6),(6,48,4,3)],grass=[(26,13,4,4),(9,26,4,4),(12,40,4,3),(23,45,4,3)],events=[(14,7),(21,26),(5,28),(11,20)]),
205:dict(biome='mountain',main=[(0,16),(7,16),(13,9),(22,8),(28,15),(37,23),(46,23),(50,16),(55,16)],branches=[[(13,9),(14,22),(24,25),(37,23)],[(28,15),(37,8),(45,8)]],formations=[(5,5,4,3),(19,16,4,4),(7,27,5,4),(31,5,4,3),(42,15,6,4),(51,5,3,4),(30,28,4,2)],grass=[(12,13,3,3),(23,21,4,4),(35,13,4,3),(46,10,4,3),(46,27,4,2)],events=[(8,18),(28,17),(45,8),(22,10)]),
206:dict(biome='coast',main=[(0,16),(8,16),(16,10),(25,10),(34,17),(44,17),(51,12),(57,16)],branches=[[(16,10),(15,20),(25,23),(34,17)],[(44,17),(50,17),(50,22)]],formations=[(6,5,4,3),(22,5,4,3),(37,6,5,3),(53,5,3,3),(28,17,3,3)],grass=[(12,5,4,2),(20,17,3,3),(37,23,5,2),(50,7,3,2)],events=[(8,14),(34,18),(51,22),(24,12)]),
207:dict(biome='forest',main=[(17,55),(17,49),(25,41),(23,33),(23,31),(12,31),(10,30),(10,28),(8,18),(19,11),(17,0)],branches=[[(25,41),(10,43),(7,37),(10,28)],[(8,18),(24,19),(28,12),(19,11)],[(10,43),(5,47)]],formations=[(5,7,4,5),(27,5,4,4),(14,19,3,5),(29,28,3,6),(5,29,3,5),(17,36,4,4),(28,51,4,3)],grass=[(7,45,3,4),(14,31,4,3),(25,24,4,3),(24,9,4,4)],events=[(20,48),(11,29),(5,47),(10,18)]),
208:dict(biome='mountain',main=[(41,21),(35,21),(29,29),(19,29),(10,21),(12,12),(21,7),(21,0)],branches=[[(29,29),(30,35),(17,36),(10,29),(10,21)],[(12,12),(7,9),(5,6)]],formations=[(32,6,7,5),(21,18,6,5),(5,17,3,4),(6,34,3,5),(36,32,4,6),(26,40,6,2)],grass=[(30,17,3,3),(13,33,4,3),(17,10,4,3),(7,7,3,3)],events=[(36,19),(19,27),(5,6),(12,14)]),
209:dict(biome='coast',main=[(43,16),(36,16),(30,9),(19,9),(12,16),(13,22)],branches=[[(30,9),(28,20),(20,20),(20,23),(14,23),(14,22),(12,22),(12,16)],[(19,9),(10,7),(6,10)]],formations=[(6,4,4,2),(23,5,3,2),(37,5,3,3),(16,15,3,2),(34,23,4,2)],grass=[(10,10,4,3),(20,19,4,3),(33,12,3,3)],events=[(35,14),(20,11),(6,10),(28,10)]),
210:dict(biome='mountain',main=[(16,47),(16,42),(23,36),(23,27),(8,23),(8,14),(17,8)],branches=[[(23,27),(27,20),(25,12),(17,8)],[(8,14),(5,8),(9,5)]],formations=[(7,35,5,6),(16,29,4,4),(14,17,4,4),(28,6,2,5),(5,19,2,3),(28,39,2,5)],grass=[(12,38,3,3),(25,23,3,3),(11,10,4,3),(9,5,3,2)],events=[(17,40),(8,25),(9,5),(22,30)]),
211:dict(biome='forest',main=[(0,16),(7,16),(13,9),(24,10),(30,18),(39,18),(42,10)],branches=[[(13,9),(13,22),(25,25),(30,18)],[(24,10),(32,5),(39,6),(42,10)],[(13,22),(7,25)]],formations=[(5,5,4,3),(19,5,4,3),(19,17,4,3),(32,12,3,3),(38,26,5,3),(44,23,2,5)],grass=[(9,23,4,3),(24,21,4,3),(37,10,4,3),(27,6,3,2)],events=[(7,18),(29,19),(7,25),(14,11)]),
212:dict(biome='mountain',main=[(17,45),(17,39),(25,32),(23,23),(9,18),(9,10),(18,6)],branches=[[(25,32),(12,31),(7,25),(9,18)],[(23,23),(28,15),(27,8),(18,6)]],formations=[(6,38,4,5),(17,25,4,4),(6,5,3,3),(20,13,5,4),(30,38,2,4),(30,20,2,4)],grass=[(10,33,4,3),(25,27,3,3),(12,12,4,3),(25,9,4,3)],events=[(19,38),(22,24),(18,6),(9,20)]),
}
def load(p): return json.loads(p.read_bytes())
def neighbors(p):
 x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def passable(v): return not v&0xc00
def reachable(a,w,h,origin,blocked=()):
 blocked=set(blocked); seen=set()
 if origin in blocked or not passable(a[origin[1]*w+origin[0]]):return seen
 q=collections.deque([origin]);seen.add(origin)
 while q:
  for x,y in neighbors(q.popleft()):
   if 0<=x<w and 0<=y<h and (x,y) not in blocked and (x,y) not in seen and passable(a[y*w+x]):
    seen.add((x,y));q.append((x,y))
 return seen
def segment(p,q):
 x,y=p;xx,yy=q;n=max(abs(xx-x),abs(yy-y),1)
 return [(round(x+(xx-x)*i/n),round(y+(yy-y)*i/n)) for i in range(n+1)]
def ellipse(x,y,rx,ry):
 return {(xx,yy) for yy in range(y-ry,y+ry+1) for xx in range(x-rx,x+rx+1) if ((xx-x)/max(1,rx))**2+((yy-y)/max(1,ry))**2<=1}
def make(number,design,layouts):
 name=f'FireOpalRoute{number}';mp=M/name/'map.json';d=load(mp);l=layouts[d['layout']];w,h=l['width'],l['height'];bp=R/l['blockdata_filepath']
 old=list(struct.unpack('<'+'H'*(w*h),bp.read_bytes()))
 biome=design['biome'];base=SAND if biome=='desert' else BEACH if biome=='coast' else GRASS
 trail=BEACH if biome=='desert' else SAND if biome=='coast' else TRAIL
 interior=lambda p: 2<=p[0]<w-2 and 2<=p[1]<h-2
 coords={(x,y) for y in range(h) for x in range(w)}
 water={p for p in coords if biome=='coast' and (old[p[1]*w+p[0]]&1023) in (0x170,0x123,0x125,0x12b,0x12c,0x12d) and not passable(old[p[1]*w+p[0]])}
 a=old[:]
 for x,y in coords:
  if interior((x,y)):a[y*w+x]=WATER if (x,y) in water else base
 def setv(p,v):
  if interior(p) and p not in water:a[p[1]*w+p[0]]=v
 center=set();road=set();protected=set()
 def path(points,r):
  for p,q in zip(points,points[1:]):
   for x,y in segment(p,q):
    center.add((x,y))
    for yy in range(y-r,y+r+1):
     for xx in range(x-r,x+r+1):
      if abs(xx-x)+abs(yy-y)<=r+1 and interior((xx,yy)) and (xx,yy) not in water:
       road.add((xx,yy));setv((xx,yy),trail)
 for points in design['branches']:path(points,1)
 path(design['main'],2)
 protected|=road
 # Coherent formations rather than isolated obstacle spam. Keep a one-tile margin around the trail.
 margin=protected|{q for p in protected for q in neighbors(p)}
 rock=biome in ('desert','mountain')
 for x,y,rx,ry in design['formations']:
  if biome=='forest':rx+=2;ry+=2
  area={p for p in ellipse(x,y,rx,ry) if interior(p) and p not in margin and p not in water}
  if rock:
   # Native rock-wall blocks: coherent top/body and bottom face, not independent boulder stamps.
   for xx,yy in sorted(area):
    left=(xx-1,yy) not in area;right=(xx+1,yy) not in area;bottom=(xx,yy+1) not in area
    setv((xx,yy),(0x478 if bottom else 0x470) if left else (0x47A if bottom else 0x472) if right else (0x479 if bottom else 0x471))
  else:
   # Close-packed native tree graphics with complete 2x3 footprints.
   for yy in range(y-ry,y+ry+1,3):
    for xx in range(x-rx+(yy//3)%2,x+rx+1,2):
     cells={(xx+i,yy+j) for j in range(3) for i in range(2)}
     if cells<=area:
      for j,row in enumerate(TREE):
       for i,t in enumerate(row):setv((xx+i,yy+j),t)
 # Encounter fields: irregular ovals except cultivated rows on Route 202.
 grass=LONG if biome=='forest' else TALL
 for x,y,rx,ry in design['grass']:
  cells=ellipse(x,y,rx,ry)
  if biome=='farm':cells={(xx,yy) for xx in range(x-rx,x+rx+1) for yy in range(y-ry,y+ry+1)}
  for p in cells:
   xx,yy=p
   if interior(p) and p not in road and p not in water and passable(a[yy*w+xx]):setv(p,grass)
 # Grassy dune margins surround the encounter patches rather than abrupt grass on bare sand.
 if biome=='coast':
  for x,y,rx,ry in design['grass']:
   for p in ellipse(x,y,rx+2,ry+1):
    xx,yy=p
    if interior(p) and p not in road and p not in water and a[yy*w+xx]==base:
     setv(p,GRASS)
  # Native beach-water transitions follow the actual shoreline; retain blocked water
  # and the original two-tile map boundary.
  for x,y in sorted(water):
   if not interior((x,y)):continue
   n=(x,y-1) in water;west=(x-1,y) in water;east=(x+1,y) in water
   if not n:k=0x12b if west and not east else 0x12d if east and not west else 0x12c
   elif not west:k=0x125
   elif not east:k=0x123
   else:k=0x170
   a[y*w+x]=(WATER&~1023)|k
 # Use restrained native wildflower details along cultivated and forest clearings.
 if biome in ('farm','forest'):
  for x,y,rx,ry in design['grass']:
   for xx,yy in sorted(ellipse(x,y,rx+1,ry+1)):
    if interior((xx,yy)) and (xx,yy) not in road and a[yy*w+xx]==GRASS and (xx*7+yy*11+number)%13==0:
     setv((xx,yy),0x3004)
 # Boundary entries remain byte-identical. Every open gate tile must be walkably connected.
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and passable(old[p[1]*w+p[0]])}
 assert gates,name
 origin=min(gates);seen=reachable(a,w,h,origin)
 assert gates<=seen,(name,'unreachable gate',gates-seen)
 # Remove isolated walkable pockets, but not water, and keep all authored branches connected.
 for p in coords-seen:
  x,y=p
  if interior(p) and passable(a[y*w+x]):setv(p,0x471 if rock else 0x4c7)
 seen=reachable(a,w,h,origin);assert gates<=seen
 assert len(seen)>w*h*.35,(name,'insufficient walkable space')
 # Reposition existing events along intentional paths. Keep scripts, flags and rewards unchanged.
 assert len(d['object_events'])==3 and len(d['bg_events'])==1
 used=set()
 def place(anchor,prefer_edge=True):
  candidates=[p for p in seen if interior(p) and p not in used and p not in water and any(q in road and q in seen and q not in used for q in neighbors(p))]
  def score(p):
   dist=(p[0]-anchor[0])**2+(p[1]-anchor[1])**2
   return (dist+(4 if prefer_edge and p in center else 0),p)
  for p in sorted(candidates,key=score):
   trial=used|{p}; s=reachable(a,w,h,origin,trial)
   if gates<=s and all(any(q in s for q in neighbors(e)) for e in trial):
    used.add(p);return p,s
  raise ValueError((name,'no reachable event',anchor))
 for i,o in enumerate(d['object_events']+d['bg_events']):
  p,_=place(design['events'][i],i!=2)
  o['x'],o['y']=p
  if i==3:setv(p,SIGN)
  else:setv(p,trail)
  if i==1:
   # Face an open trail tile; do not raise sight range beyond a clear approach.
   facing=[('RIGHT',(p[0]+1,p[1])),('LEFT',(p[0]-1,p[1])),('DOWN',(p[0],p[1]+1)),('UP',(p[0],p[1]-1))]
   f,q=max(facing,key=lambda fq:(fq[1] in center,fq[1] in road,fq[1] in seen))
   assert q in seen
   o['movement_type']='MOVEMENT_TYPE_FACE_'+f
 s=reachable(a,w,h,origin,used)
 assert gates<=s and all(any(q in s for q in neighbors(e)) for e in used)
 assert all(a[y*w+x]==old[y*w+x] for x,y in coords if not interior((x,y)))
 assert all(p in s or p in used for p in road if p not in water),(name,'unreachable trail')
 assert sum(t==grass for t in a)>15,(name,'encounter area too small')
 secondary=l['secondary_tileset'].removeprefix('gTileset_').lower().replace('evergrande','ever_grande')
 count=(R/'data/tilesets/secondary'/secondary/'metatiles.bin').stat().st_size//16
 assert all((t&1023)<512+count for t in a)
 print(name,'walkable',len(s),'of',w*h,'grass',sum(t==grass for t in a),'metatiles',len({t&1023 for t in a}),'events',[(o['x'],o['y']) for o in d['object_events']+d['bg_events']])
 return {bp:struct.pack('<'+'H'*(w*h),*a),mp:(json.dumps(d,indent=2)+'\n').encode()}
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');parser.add_argument('--routes',nargs='+',type=int,default=list(DESIGNS));args=parser.parse_args()
 layouts={x['id']:x for x in load(L/'layouts.json')['layouts']}
 outputs={}
 for n in args.routes:outputs.update(make(n,DESIGNS[n],layouts))
 if args.apply:
  backup=Path(tempfile.mkdtemp(prefix='fire-opal-route-redesign-'))
  for p,b in outputs.items():
   q=backup/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  for p,b in outputs.items():p.write_bytes(b)
  print('BACKUP',backup,'APPLIED',len(outputs),'files')
 else:print('DRY RUN PASSED',len(outputs),'files')
if __name__=='__main__':main()
