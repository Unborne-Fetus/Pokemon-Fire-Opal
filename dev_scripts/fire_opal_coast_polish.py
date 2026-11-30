"""Distinct coastal geography while retaining map connections and all events."""
from pathlib import Path
import json,struct,collections,subprocess,argparse,tempfile,shutil
ROOT=Path('.'); L=ROOT/'data/layouts'; M=ROOT/'data/maps'
BASE='d00d68cf0a4b8fc261fc463969637e5ccb32be41'
BEACH=0x3124;SAND=0x3121;GRASS=0x3001;TUFT=0x3002;FLOWER=0x3004
WATER=0x1570;TREE=((0x5d4,0x5d5),(0x5dc,0x5dd),(0x5e4,0x5e5))
WATER_IDS={0x170,0x123,0x125,0x12b,0x12c,0x12d}
PLANS={
206:dict(shore=[(2,27),(6,25),(11,24),(15,25),(20,27),(25,28),(30,27),(35,25),(39,26),(44,28),(48,27),(53,25),(55,26)],greens=[(7,8,5,3),(18,4,5,2),(28,6,5,3),(44,4,4,2),(49,19,5,2),(10,22,6,3),(30,24,3,2)],trees=[(5,20),(8,21),(17,3),(22,4),(27,5),(39,3),(43,3),(46,18)],flowers=[(10,21),(19,4),(29,5),(49,19)]),
209:dict(shore=[(2,26),(5,24),(9,23),(13,25),(17,26),(21,27),(25,26),(30,23),(33,21),(36,21),(39,24),(41,26)],greens=[(7,5,4,2),(17,4,5,2),(28,4,6,2),(38,8,3,3),(29,15,3,2),(5,19,3,3)],trees=[(5,3),(15,3),(20,3),(27,3),(31,3),(37,8),(5,17)],flowers=[(8,5),(19,5),(30,5),(38,11)])
}
def original(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def adj(p):
 x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def make(n,plan,ls):
 name=f'FireOpalRoute{n}';mp=M/name/'map.json';d=json.loads(original(mp));l=ls[d['layout']];w,h=l['width'],l['height'];bp=ROOT/l['blockdata_filepath']
 old=list(struct.unpack('<'+'H'*(w*h),original(bp)));a=old[:]
 def idx(p):return p[1]*w+p[0]
 def inner(p):return 2<=p[0]<w-2 and 2<=p[1]<h-2
 def water(v):return v&1023 in WATER_IDS
 def walk(p):x,y=p;return 0<=x<w and 0<=y<h and not a[idx(p)]&0xc00
 coords={(x,y) for y in range(h) for x in range(w)}
 events={(o['x'],o['y']) for o in d['object_events']+d['bg_events']}
 protected=events|{q for p in events for q in adj(p)}
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and walk(p)}
 def reach():
  seen={min(gates)};q=collections.deque(seen)
  while q:
   for p in adj(q.popleft()):
    if p not in seen and p not in events and walk(p):seen.add(p);q.append(p)
  return seen
 def valid():
  seen=reach()
  return gates<=seen and all(any(q in seen for q in adj(e)) for e in events) and all(not walk(p) or p in seen or p in events for p in coords)
 def attempt(c):
  prev={p:a[idx(p)] for p in c}
  for p,v in c.items():a[idx(p)]=v
  if valid():return True
  for p,v in prev.items():a[idx(p)]=v
  return False
 # Recompose water only within the interior; preserve events, encounter grass, trees and borders.
 coast={}
 for (x,y),(xx,yy) in zip(plan['shore'],plan['shore'][1:]):
  for t in range(x,xx+1):coast[t]=round(y+(yy-y)*(t-x)/(xx-x))
 for x,y in sorted(coords):
  p=x,y
  if not inner(p) or x not in coast:continue
  v=a[idx(p)]
  if water(v) or (v in (BEACH,SAND) and p not in protected):
   a[idx(p)]=WATER if y>=coast[x] else BEACH if water(v) else v
 assert valid(),(name,'shoreline geometry')
 # Apply native stock water edges consistently with existing coastal maps.
 sea={p for p in coords if water(a[idx(p)])}
 for x,y in sea:
  if not inner((x,y)):continue
  north=(x,y-1) in sea;west=(x-1,y) in sea;east=(x+1,y) in sea
  if not north:k=0x12b if west and not east else 0x12d if east and not west else 0x12c
  elif not west:k=0x125
  elif not east:k=0x123
  else:k=0x170
  a[idx((x,y))]=(WATER&~1023)|k
 # Preserve visible sand trails; convert only off-trail bare sand to coastal scrub.
 for x,y,rx,ry in plan['greens']:
  c={}
  for xx in range(x-rx,x+rx+1):
   for yy in range(y-ry,y+ry+1):
    p=xx,yy
    if inner(p) and p not in protected and ((xx-x)/rx)**2+((yy-y)/ry)**2<=1 and a[idx(p)]==BEACH:
     c[p]=TUFT if (xx+3*yy)%7==0 else GRASS
  assert attempt(c),name
 count=0
 for x,y in plan['trees']:
  for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(0,2)):
   c={(x+dx+i,y+dy+j):v for j,row in enumerate(TREE) for i,v in enumerate(row)}
   if all(inner(p) and p not in protected and a[idx(p)] in (GRASS,TUFT,FLOWER) for p in c) and attempt(c):count+=1;break
 for x,y in plan['flowers']:
  for p in [(x,y),(x+1,y),(x,y+1)]:
   if inner(p) and p not in protected and a[idx(p)]==GRASS:a[idx(p)]=FLOWER
 assert valid(),name
 assert all(a[idx(p)]==old[idx(p)] for p in coords if not inner(p))
 assert sum((t&1023)==13 for t in a)==sum((t&1023)==13 for t in old)
 assert all(a[idx(p)]==old[idx(p)] for p in events)
 print(name,'changed',sum(a!=b for a,b in zip(a,old)),'water',sum(map(water,old)),'->',sum(map(water,a)),'new trees',count,'reachable',len(reach()))
 return bp,struct.pack('<'+'H'*(w*h),*a)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 ls={x['id']:x for x in json.loads((L/'layouts.json').read_bytes())['layouts']}
 out=dict(make(n,plan,ls) for n,plan in PLANS.items())
 if args.apply:
  backup=Path(tempfile.mkdtemp(prefix='fire-opal-coast-'))
  for p in out:
   q=backup/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out),'files')
 else:print('DRY RUN PASSED',len(out),'files')
if __name__=='__main__':main()
