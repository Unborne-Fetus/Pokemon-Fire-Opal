"""Individual forest detail pass, preserving every entrance, event and encounter."""
from pathlib import Path
import argparse,collections,json,struct,subprocess
BASE='41bdaf553a0eec0bab35c7752729788d08cdd897'
TREE=((0x5d4,0x5d5),(0x5dc,0x5dd),(0x5e4,0x5e5))
G=0x3001;P=0x31d9;FLOWER=0x3004;TUFT=0x3002;LONG=0x3015
PLANS={
204:dict(trees=[(5,12),(6,15),(13,13),(26,17),(17,22),(5,32),(12,34),(28,32),(26,35),(11,46)],flowers=[(8,13),(13,32),(9,37),(10,43)],narrow=[(8,15,14,19),(19,27,27,34),(13,40,20,48)]),
207:dict(trees=[(5,12),(4,15),(13,12),(20,14),(17,22),(19,24),(27,17),(5,34),(10,35),(6,49),(25,45),(27,42)],flowers=[(7,43),(10,40),(13,24),(23,44)],narrow=[(6,15,12,19),(20,35,27,39),(17,44,24,50)]),
211:dict(trees=[(5,9),(19,10),(27,6),(31,14),(37,15),(41,16),(6,26),(14,26),(20,27),(28,26)],flowers=[(40,11),(38,13),(11,25),(25,27),(8,11)],narrow=[(7,10,15,14),(24,15,31,21),(34,16,42,20)])
}
def words(b):return list(struct.unpack('<'+'H'*(len(b)//2),b))
def base(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def adj(p):x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def make(n,plan,ls):
 name=f'FireOpalRoute{n}';mp=Path(f'data/maps/{name}/map.json');d=json.loads(base(mp));l=ls[d['layout']];w,h=l['width'],l['height'];bp=Path(l['blockdata_filepath']);old=words(base(bp));a=old[:]
 def idx(p):return p[1]*w+p[0]
 coords={(x,y) for y in range(h) for x in range(w)}
 def inner(p):return 2<=p[0]<w-2 and 2<=p[1]<h-2
 events={(o['x'],o['y']) for o in d['object_events']+d['bg_events']};protect=events|{q for p in events for q in adj(p)}
 def walk(p):return p in coords and not a[idx(p)]&0xc00
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and walk(p)}
 def reach():
  s={min(gates)};q=collections.deque(s)
  while q:
   for p in adj(q.popleft()):
    if p not in s and p not in events and walk(p):s.add(p);q.append(p)
  return s
 initial=reach()
 def valid():
  s=reach()
  return gates<=s and all(any(q in s for q in adj(e)) for e in events) and all(p in s or p in events or not walk(p) for p in initial)
 def attempt(changes):
  prev={p:a[idx(p)] for p in changes}
  for p,v in changes.items():a[idx(p)]=v
  if valid():return True
  for p,v in prev.items():a[idx(p)]=v
  return False
 # Repair incomplete native tree stamps, using inferred top-left coordinates.
 parts={v:(i,j) for j,row in enumerate(TREE) for i,v in enumerate(row)}
 origins={(x-parts[a[idx((x,y))]][0],y-parts[a[idx((x,y))]][1]) for x,y in coords if a[idx((x,y))] in parts}
 repaired=0
 for x,y in sorted(origins):
  stamp={(x+i,y+j):v for j,row in enumerate(TREE) for i,v in enumerate(row)}
  if all(p in coords and a[idx(p)]==v for p,v in stamp.items()):continue
  if all(inner(p) and p not in protect and a[idx(p)] in (G,FLOWER,TUFT,v) for p,v in stamp.items()) and attempt(stamp):repaired+=1;continue
  orphans={p:G for p,v in stamp.items() if inner(p) and p not in protect and a[idx(p)]==v}
  if orphans and attempt(orphans):repaired+=1
 # Reduce path margins in selected wide sections; never narrow gate approaches or alter grass behavior.
 narrowed=0
 for x0,y0,x1,y1 in plan['narrow']:
  path={p for p in coords if a[idx(p)]==P}
  for x,y in sorted(path):
   p=(x,y)
   if not (x0<=x<=x1 and y0<=y<=y1 and inner(p) and p not in protect):continue
   if sum(q in path for q in adj(p))<=2 and any(q in coords and a[idx(q)]==G for q in adj(p)):
    a[idx(p)]=G;narrowed+=1
 # Fill selected open forest pockets with complete tree groups.
 planted=0
 for x,y in plan['trees']:
  for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(-2,0),(2,0),(0,2)):
   stamp={(x+dx+i,y+dy+j):v for j,row in enumerate(TREE) for i,v in enumerate(row)}
   if all(inner(p) and p not in protect and a[idx(p)] in (G,FLOWER,TUFT) for p in stamp) and attempt(stamp):
    planted+=1;break
 # Ground details along clearings.
 for x,y in plan['flowers']:
  for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1)):
   p=(x+dx,y+dy)
   if inner(p) and p not in protect and a[idx(p)]==G:a[idx(p)]=FLOWER if not dx and not dy else TUFT
 assert valid(),name
 assert all(a[idx(p)]==old[idx(p)] for p in coords if not inner(p) or p in protect)
 assert a.count(LONG)==old.count(LONG)
 assert all(all((x+i,y+j) in coords and a[idx((x+i,y+j))]==v for j,row in enumerate(TREE) for i,v in enumerate(row)) for x,y in {(x-parts[a[idx((x,y))]][0],y-parts[a[idx((x,y))]][1]) for x,y in coords if a[idx((x,y))] in parts}), (name,'remaining incomplete tree')
 print(name,'repaired trees',repaired,'new trees',planted,'narrowed path tiles',narrowed,'changed',sum(x!=y for x,y in zip(a,old)),'encounter tiles',a.count(LONG),'reachable',len(reach()))
 return bp,struct.pack('<'+'H'*(w*h),*a)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 ls={x['id']:x for x in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 out=dict(make(n,p,ls) for n,p in PLANS.items())
 if args.apply:
  for p,b in out.items():
   assert p.read_bytes()==base(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
