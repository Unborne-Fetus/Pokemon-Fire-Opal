"""Shape mountain walls into connected ridges, preserving routes and events."""
from pathlib import Path
import argparse,collections,json,struct,subprocess
BASE='6f5e1f8bf9a5eb22c301fa916016742d640cfd35'
ROUTES=(203,205,208,210,212)
ROCK={0x470,0x471,0x472,0x478,0x479,0x47a}
FLOOR={0x3001,0x3002,0x3004}
# Favor north/south ridges in the highlands and lateral escarpments in the foothills.
ANCHORS={203:[(10,14),(25,8),(28,47)],205:[(34,5),(44,5),(9,27)],208:[(30,9),(7,31),(35,29)],210:[(9,31),(25,5),(9,18)],212:[(26,4),(5,12),(27,34)]}
def source(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def adj(p):x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
def make(n,ls):
 name=f'FireOpalRoute{n}';mp=Path(f'data/maps/{name}/map.json');d=json.loads(source(mp));l=ls[d['layout']];w,h=l['width'],l['height'];p=Path(l['blockdata_filepath']);b=source(p);old=list(struct.unpack('<'+'H'*(w*h),b));a=old[:]
 coords={(x,y) for y in range(h) for x in range(w)}
 def ix(p):return p[1]*w+p[0]
 def inner(p):return 2<=p[0]<w-2 and 2<=p[1]<h-2
 events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
 protect=events|{q for e in events for q in adj(e)}
 def walk(p):return p in coords and not a[ix(p)]&0xc00
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and walk(p)}
 def reach():
  seen={min(gates)};q=collections.deque(seen)
  while q:
   for p in adj(q.popleft()):
    if p not in seen and p not in events and walk(p):seen.add(p);q.append(p)
  return seen
 initial=reach()
 def valid():
  s=reach()
  return gates<=s and all(any(q in s for q in adj(e)) for e in events) and all(not walk(p) or p in s or p in events for p in initial)
 def comps():
  rem={p for p in coords if a[ix(p)] in ROCK};out=[]
  while rem:
   x=min(rem);rem.remove(x);s={x};q=collections.deque(s)
   while q:
    for z in adj(q.popleft()):
     if z in rem:rem.remove(z);s.add(z);q.append(z)
   out.append(s)
  return sorted(out,key=lambda s:(-len(s),min(s)))
 before=len(comps());joins=0;added=0
 def eligible(p):return p in coords and inner(p) and p not in protect and a[ix(p)] in FLOOR
 for ax,ay in ANCHORS[n]:
  cs=comps();owner={p:i for i,c in enumerate(cs) for p in c}
  candidates=[]
  # Find short local joins from any existing wall to another, without crossing grass or paths.
  for i,c in enumerate(cs):
   if len(c)<4:continue
   starts=sorted(p for p in c if abs(p[0]-ax)+abs(p[1]-ay)<=10 and any(eligible(z) for z in adj(p)))
   q=collections.deque((p,()) for p in starts);seen=set(starts)
   while q:
    cur,path=q.popleft()
    if len(path)>6:continue
    for z in adj(cur):
     j=owner.get(z)
     if j is not None and j!=i and len(cs[j])>=4 and path:
      score=(len(path)*2+sum(abs(x-ax)+abs(y-ay) for x,y in path)/len(path),len(path),path)
      candidates.append(score)
     elif z not in seen and eligible(z) and len(path)<6:
      seen.add(z);q.append((z,path+(z,)))
  for _,_,path in sorted(set(candidates)):
   core=set(path)
   # Expand to a two-tile cross-section where possible, but avoid consuming trails.
   wider=core|{z for q in core for z in adj(q) if eligible(z) and sum(r in core or r in owner for r in adj(z))>=2}
   for cells in (wider,core):
    prev={q:a[ix(q)] for q in cells}
    for q in cells:a[ix(q)]=0x471
    if valid() and len(comps())<len(cs):
     joins+=1;added+=len(cells);break
    for q,v in prev.items():a[ix(q)]=v
   else:continue
   break
 after=len(comps())
 # Rebuild the exposed cliff perimeter using the native top, middle and lower edge family.
 # Only modify existing blocked rock, and preserve the outer two tiles exactly.
 rocks={p for p in coords if a[ix(p)] in ROCK};edges=0
 for x,y in sorted(rocks):
  q=x,y
  if not inner(q) or q in protect:continue
  up=(x,y-1) in rocks;down=(x,y+1) in rocks;left=(x-1,y) in rocks;right=(x+1,y) in rocks
  if not up and down:k=0x468 if not left else 0x46a if not right else 0x469
  elif up and not down:k=0x478 if not left else 0x47a if not right else 0x479
  elif up and down:k=0x470 if not left else 0x472 if not right else 0x471
  else:continue
  if a[ix(q)]!=k:a[ix(q)]=k;edges+=1
 # Stock mountain interiors use a continuous 0x47B/0x47C/0x489
 # cliff-face run. Add restrained secondary rock shelves to large masses.
 shelf_anchors={203:[(17,14),(21,27)],205:[(19,17),(42,15)],208:[(21,19),(32,8)],210:[(9,33),(16,17)],212:[(21,13),(17,27)]}
 shelves=0
 for ax,ay in shelf_anchors[n]:
  candidates=[]
  for y in range(max(3,ay-4),min(h-3,ay+5)):
   row=[x for x in range(3,w-3) if a[ix((x,y))]==0x471 and (x,y) not in protect and all(a[ix(z)]==0x471 for z in ((x,y-1),(x,y+1)))]
   runs=[]
   for x in row:
    if not runs or x!=runs[-1][-1]+1:runs.append([x])
    else:runs[-1].append(x)
   for run in runs:
    if len(run)>=4:
     candidates.append((abs(y-ay)*2+abs((run[0]+run[-1])/2-ax),-len(run),y,run))
  if not candidates:continue
  _,_,y,run=min(candidates)
  # Leave a one-tile visual margin and retain the collision/elevation bits.
  for i,x in enumerate(run):
   k=0x47b if i==0 else 0x489 if i==len(run)-1 else 0x47c
   a[ix((x,y))]=k
  shelves+=1
 print(name,'native cliff shelves',shelves)
 assert valid(),name
 assert all(a[ix(p)]==old[ix(p)] for p in coords if not inner(p) or p in protect)
 assert all(a[ix(p)]==old[ix(p)] for p in coords if old[ix(p)] not in ROCK|FLOOR)
 assert after<=before and sum(x!=y for x,y in zip(a,old))>0
 print(name,'rock components',before,'->',after,'joins',joins,'added rock',added,'cliff edges',edges,'changed',sum(x!=y for x,y in zip(a,old)),'reachable',len(reach()))
 return p,struct.pack('<'+'H'*(w*h),*a),b
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 ls={x['id']:x for x in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 out=[make(n,ls) for n in ROUTES]
 if args.apply:
  for p,b,old in out:assert p.read_bytes()==old,p
  for p,b,old in out:p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
