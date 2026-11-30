"""Hand-positioned, native-metatile landmark scenery. Does not add warps or change elevations."""
from pathlib import Path
import argparse,collections,json,struct,shutil,tempfile,subprocess
R=Path('.');M=R/'data/maps';L=R/'data/layouts'
GRASS=0x3001;FLOWER=0x3004;TUFT=0x3002;TALL=0x300d;LONG=0x3015
SAND=0x3121;BEACH=0x3124;TRAIL=0x31d9;SIGN=0x3403
TREE=((0x5d4,0x5d5),(0x5dc,0x5dd),(0x5e4,0x5e5))
# Native cliff wall and floor transition blocks, all retaining stock collision.
ROCK=((0x470,0x471,0x472),(0x478,0x479,0x47a))
GRAVEL=((0x3118,0x3119,0x311a),(0x3120,0x3121,0x3122),(0x3128,0x3129,0x312a))
# Each plan gives exact anchors rather than reusing one landmark template.
PLANS={
201:dict(name='Cactus Bend',greens=[(16,15,3,2),(19,22,3,2)],rocks=[(14,17),(24,21)],flowers=[(16,15),(19,22)],gravel=[]),
202:dict(name='Orchard Lane',trees=[(21,17),(24,17),(27,17),(20,26),(26,26),(29,26)],flowers=[(21,22),(25,26),(27,22)],greens=[],gravel=[]),
203:dict(name='Nival Overlook',rocks=[(9,42),(10,46),(3,41)],gravel=[(7,40),(8,44),(10,39)],flowers=[(8,39)]),
204:dict(name='Mistwood Clearing',trees=[(3,36),(3,40),(11,36)],flowers=[(6,36),(11,39),(9,43),(5,42)],greens=[(10,36,2,2),(6,43,2,2)]),
205:dict(name='Cantera Ridge',rocks=[(38,4),(42,4),(46,4),(48,11)],gravel=[(40,6),(45,6),(40,10)]),
206:dict(name='Golden Dunes',greens=[(46,21,3,2),(49,25,3,1),(42,24,3,2)],flowers=[(45,20),(49,25)],trees=[(44,19)]),
207:dict(name='Windwood Grove',trees=[(4,40),(4,46),(11,46),(12,49)],flowers=[(7,41),(11,45),(10,49)],greens=[(11,49,3,2)]),
208:dict(name='Obsidian Pass',rocks=[(11,4),(15,5),(4,12),(12,13)],gravel=[(10,8),(12,10),(15,8)]),
209:dict(name='Candela Cove',sign=(13,23),greens=[(10,21,3,2),(19,22,3,2)],flowers=[(10,21),(19,22)],trees=[(8,18),(21,20)]),
210:dict(name='Highland Lookout',rocks=[(12,3),(18,3),(23,5),(22,11)],gravel=[(14,6),(18,9),(20,6)],flowers=[(11,8)]),
211:dict(name='Estela Woodland',trees=[(43,5),(43,12),(38,5),(38,15)],flowers=[(39,7),(42,13),(37,14)],greens=[(40,14,3,2)]),
212:dict(name='Cinder Lookout',rocks=[(11,3),(15,3),(23,3),(26,9)],gravel=[(14,6),(20,7),(20,9)]),
}
def load(p):return json.loads(p.read_bytes())
def adj(p):
 x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def make(n,plan,layouts,base_commit=None):
 name=f'FireOpalRoute{n}';mp=M/name/'map.json'
 def source(p):return subprocess.check_output(['git','show',base_commit+':'+p.as_posix()]) if base_commit else p.read_bytes()
 d=json.loads(source(mp));l=layouts[d['layout']];w,h=l['width'],l['height'];bp=R/l['blockdata_filepath']
 old=list(struct.unpack('<'+'H'*(w*h),source(bp)));a=old[:]
 coords={(x,y) for y in range(h) for x in range(w)}
 def idx(p):return p[1]*w+p[0]
 def interior(p):return 2<=p[0]<w-2 and 2<=p[1]<h-2
 events=d['object_events']+d['bg_events'];occupied={(o['x'],o['y']) for o in events}
 def passable(p):return p in coords and not a[idx(p)]&0xc00
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and passable(p)}
 def seen():
  q=collections.deque([min(gates)]);s=set(q)
  while q:
   for p in adj(q.popleft()):
    if p not in s and p not in occupied and passable(p):s.add(p);q.append(p)
  return s
 initial=seen()
 def valid():
  s=seen()
  return gates<=s and all(any(p in s for p in adj(e)) for e in occupied) and all(p in s or p in occupied for p in initial if passable(p))
 def attempt(changes):
  if not changes:return False
  b={p:a[idx(p)] for p in changes}
  for p,v in changes.items():a[idx(p)]=v
  if valid():return True
  for p,v in b.items():a[idx(p)]=v
  return False
 if 'sign' in plan:
  o=d['bg_events'][-1];prev=(o['x'],o['y']);target=plan['sign']
  assert target not in occupied and passable(target) and interior(target)
  occupied.remove(prev);occupied.add(target)
  a[idx(prev)]=BEACH;a[idx(target)]=SIGN
  o['x'],o['y']=target
  assert valid(),(name,'sign relocation')
 # Decorated land preserves grass encounters and avoids blocking the authored trails.
 floor={GRASS,FLOWER,TUFT,SAND,BEACH};pathed=floor|{TRAIL}
 def plain(p,allowed=floor):return interior(p) and p not in occupied and a[idx(p)] in allowed
 def stamp(anchor,tiles,allowed=floor):
  x,y=anchor
  # Search a very small neighborhood to accommodate existing geometry.
  candidates=[(x+dx,y+dy) for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(-2,0),(2,0),(0,-2),(0,2),(-1,-1),(1,1))]
  for xx,yy in candidates:
   c={(xx+i,yy+j):v for j,row in enumerate(tiles) for i,v in enumerate(row)}
   if all(plain(p,allowed) for p in c) and attempt(c):return True
  return False
 for x,y,rx,ry in plan.get('greens',[]):
  changes={}
  for yy in range(y-ry,y+ry+1):
   for xx in range(x-rx,x+rx+1):
    p=xx,yy
    if ((xx-x)/rx)**2+((yy-y)/ry)**2<=1 and plain(p):
     changes[p]=TUFT if (xx+2*yy)%5==0 else GRASS
  attempt(changes)
 rocks=sum(stamp(p,ROCK) for p in plan.get('rocks',[]))
 trees=sum(stamp(p,TREE) for p in plan.get('trees',[]))
 # Join nearby gravel anchors into a natural contour, without taking encounter tiles.
 anchors=plan.get('gravel',[])
 area=set()
 for x,y in anchors:
  for yy in range(y-2,y+3):
   for xx in range(x-3,x+4):
    if ((xx-x)/3)**2+((yy-y)/2)**2<=1 and plain((xx,yy),pathed):area.add((xx,yy))
 for (x,y),(xx,yy) in zip(anchors,anchors[1:]):
  steps=max(abs(xx-x),abs(yy-y),1)
  if steps>8:continue
  for i in range(steps+1):
   px=round(x+(xx-x)*i/steps);py=round(y+(yy-y)*i/steps)
   for q in ((px,py),(px+1,py),(px,py+1),(px-1,py),(px,py-1)):
    if plain(q,pathed):area.add(q)
 # Thin isolated pixels are not meaningful terrain contours.
 area={q for q in area if sum(z in area for z in adj(q))>=2}
 gravel_changes={}
 for x,y in area:
  row=0 if (x,y-1) not in area else 2 if (x,y+1) not in area else 1
  col=0 if (x-1,y) not in area else 2 if (x+1,y) not in area else 1
  gravel_changes[(x,y)]=GRAVEL[row][col]
 gravel=len(gravel_changes) if attempt(gravel_changes) else 0
 for x,y in plan.get('flowers',[]):
  # A small cluster of actual stock grass and wildflower metatiles.
  c={}
  for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(-1,1),(1,-1)):
   p=(x+dx,y+dy)
   if plain(p) and a[idx(p)] in (GRASS,TUFT,FLOWER):c[p]=FLOWER if (dx+dy)%2==0 else TUFT
  attempt(c)
 assert valid(),name
 assert all(a[idx(p)]==old[idx(p)] for p in coords if not interior(p)),name
 assert sum(v in (TALL,LONG) for v in a)==sum(v in (TALL,LONG) for v in old),name
 change=sum(x!=y for x,y in zip(a,old))
 assert change>=6,(name,change)
 print(name,plan['name'],'changed',change,'rock formations',rocks,'tree groups',trees,'gravel patches',gravel,'reachable',len(seen()))
 out={bp:struct.pack('<'+'H'*(w*h),*a)}
 if 'sign' in plan:out[mp]=(json.dumps(d,indent=2)+'\n').encode()
 return out
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');ap.add_argument('--base-commit');args=ap.parse_args()
 ls={l['id']:l for l in load(L/'layouts.json')['layouts']};outputs={}
 for n,plan in PLANS.items():outputs.update(make(n,plan,ls,args.base_commit))
 if args.apply:
  backup=Path(tempfile.mkdtemp(prefix='fire-opal-physical-landmarks-'))
  for p in outputs:
   q=backup/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  for p,b in outputs.items():p.write_bytes(b)
  print('APPLIED',len(outputs),'files; backup',backup)
 else:print('DRY RUN PASSED',len(outputs),'files')
if __name__=='__main__':main()
