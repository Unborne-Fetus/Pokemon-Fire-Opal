"""Finish sandy route entrances and add stock-compatible woodland pools."""
from pathlib import Path
import argparse,collections,json,struct,subprocess
BASE='b848b7e7a398704ef85fcc15f8b5dc4559268b4f'
L=Path('data/layouts/layouts.json')
LS={l['id']:l for l in json.loads(L.read_bytes())['layouts']}
FLOOR={0x3001,0x3002,0x3004}
PONDS={204:((18,29),(18,13),(24,36)),211:((34,4),(19,12),(25,27))}
SAND_GATES={201:0x124,206:0x121,209:0x121}
def base(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def adj(p):x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
def make(n):
 name=f'FireOpalRoute{n}';mp=Path(f'data/maps/{name}/map.json');d=json.loads(base(mp));l=LS[d['layout']];w,h=l['width'],l['height'];bp=Path(l['blockdata_filepath']);old=list(struct.unpack('<'+'H'*(w*h),base(bp)));a=old[:]
 coords={(x,y) for y in range(h) for x in range(w)}
 def ix(p):return p[1]*w+p[0]
 events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
 protect=events|{q for e in events for q in adj(e)}
 def edge(di,depth):return [(i,depth) for i in range(w)] if di=='up' else [(i,h-1-depth) for i in range(w)] if di=='down' else [(depth,i) for i in range(h)] if di=='left' else [(w-1-depth,i) for i in range(h)]
 gates={p for p in coords if (p[0] in (0,w-1) or p[1] in (0,h-1)) and not old[ix(p)]&0xc00}
 # Native water tiles, even with collision bits clear, cannot be walked on at elevation three.
 def walk(p):return p in coords and not a[ix(p)]&0xc00 and a[ix(p)]&1023 not in (0xa1,0xb0,0xb1,0xb2,0xb8,0xba,0xc2)
 def reach():
  s={min(gates)};q=collections.deque(s)
  while q:
   for p in adj(q.popleft()):
    if p not in s and p not in events and walk(p):s.add(p);q.append(p)
  return s
 initial=reach()
 def valid():
  s=reach()
  return gates<=s and all(any(q in s for q in adj(e)) for e in events) and all(not walk(p) or p in s or p in events for p in initial)
 allowed_boundary=set()
 if n in SAND_GATES:
  k=SAND_GATES[n]
  for c in d.get('connections') or []:
   di=c['direction'];e=edge(di,0)
   for i,p in enumerate(e):
    if p not in gates:continue
    for dep in (0,1):
     q=edge(di,dep)[i]
     assert q not in protect and not old[ix(q)]&0xc00
     a[ix(q)]=(old[ix(q)]&~1023)|k;allowed_boundary.add(q)
  print(name,'matched path approach',len(allowed_boundary),'tiles')
 if n in PONDS:
  # Pattern taken from native Route 102: top and side grass-water edges,
  # still water interior, and the native grassy southern bank.
  found=False
  for ww,hh in ((5,4),(4,4),(4,3)):
   candidates=[]
   for y in range(3,h-hh-2):
    for x in range(3,w-ww-2):
     footprint={(x+i,y+j) for j in range(hh) for i in range(ww)}
     if any(p in protect or a[ix(p)] not in FLOOR for p in footprint):continue
     dist=min((x+(ww-1)/2-u)**2+(y+(hh-1)/2-v)**2 for u,v in PONDS[n])
     candidates.append((dist,x,y))
   for _,x,y in sorted(candidates):
    changes={}
    for j in range(hh):
     for i in range(ww):
      # Native expanding bank: Route 102 uses the 0xC2 inside corner
      # when the pool widens on the eastern side.
      if j==0:
       if i==ww-1:continue
       tile=0x10b0 if i==0 else 0x10b2 if i==ww-2 else 0x10b1
      elif j==1:
       tile=0x10b8 if i==0 else 0x10c2 if i==ww-2 else 0x10b2 if i==ww-1 else 0x10a1
      elif j==hh-1:tile=0x3002
      else:tile=0x10b8 if i==0 else 0x10ba if i==ww-1 else 0x10a1
      changes[(x+i,y+j)]=tile
    prev={p:a[ix(p)] for p in changes}
    for p,v in changes.items():a[ix(p)]=v
    if valid():
     found=True;print(name,'native woodland pool',x,y,ww,hh);break
    for p,v in prev.items():a[ix(p)]=v
   if found:break
  assert found,(name,'no suitable pool site')
 assert valid(),name
 assert all(a[ix(p)]==old[ix(p)] for p in protect if p in coords)
 assert all(a[ix(p)]==old[ix(p)] for p in coords if (p[0]<2 or p[1]<2 or p[0]>=w-2 or p[1]>=h-2) and p not in allowed_boundary)
 assert all((a[ix(p)]&0xfc00)==(old[ix(p)]&0xfc00) for p in allowed_boundary)
 assert sum(v&1023 in (13,21) for v in a)==sum(v&1023 in (13,21) for v in old)
 print(name,'changed',sum(x!=y for x,y in zip(a,old)),'foot-reachable',len(reach()))
 return bp,struct.pack('<'+'H'*(w*h),*a)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 out=dict(make(n) for n in sorted(set(PONDS)|set(SAND_GATES)))
 if args.apply:
  for p,b in out.items():assert p.read_bytes()==base(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
