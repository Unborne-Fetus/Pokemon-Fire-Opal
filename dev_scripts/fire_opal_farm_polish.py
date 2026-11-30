"""Shape Route 202's existing wild grass into cultivated plots and orchard rows."""
from pathlib import Path
import struct,json,collections,subprocess,argparse
P=Path('data/layouts/FireOpalRoute202/map.bin');M=Path('data/maps/FireOpalRoute202/map.json')
BASE='41bdaf553a0eec0bab35c7752729788d08cdd897'
def make():
 d=json.loads(M.read_bytes());l=next(x for x in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts'] if x['id']==d['layout'])
 w,h=l['width'],l['height'];old=list(struct.unpack('<'+'H'*(w*h),subprocess.check_output(['git','show',BASE+':'+P.as_posix()])));a=old[:]
 G=0x3001;T=0x300d;SOIL=0x3121
 coords={(x,y) for y in range(h) for x in range(w)}
 def idx(p):return p[1]*w+p[0]
 def adj(p):x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
 events={(o['x'],o['y']) for o in d['object_events']+d['bg_events']}
 protect=events|{q for p in events for q in adj(p)}
 def inside(p):return 2<=p[0]<w-2 and 2<=p[1]<h-2
 grass={p for p in coords if a[idx(p)]==T}
 pending=grass.copy();groups=[]
 while pending:
  start=min(pending);q=collections.deque([start]);g={start};pending.remove(start)
  while q:
   for p in adj(q.popleft()):
    if p in pending:pending.remove(p);g.add(p);q.append(p)
  groups.append(g)
 # Preserve all old encounter groups, but add one-tile cultivated soil edges
 # and divide deeper plots into rows. Move displaced crop tiles to adjacent green land.
 changes=0
 for g in groups:
  if len(g)<5:continue
  x0=min(x for x,y in g);x1=max(x for x,y in g);y0=min(y for x,y in g);y1=max(y for x,y in g)
  rows=sorted({y for x,y in g});removed=set()
  if len(rows)>=3:
   y=rows[len(rows)//2];trial={(x,y) for x in range(x0,x1+1) if (x,y) in g and (x,y) not in protect}
   candidates=[p for p in coords if inside(p) and p not in protect and a[idx(p)]==G and x0-2<=p[0]<=x1+2 and y0-3<=p[1]<=y1+3 and p[1]!=y]
   candidates.sort(key=lambda p:(min(abs(p[1]-yy) for yy in (y0-1,y1+1)),abs(p[0]-(x0+x1)/2),p))
   if len(candidates)>=len(trial):
    removed=trial
    for p in removed:a[idx(p)]=SOIL
    for p in candidates[:len(trial)]:a[idx(p)]=T
  changes+=len(removed)
  # Soil edges enclose each field; never replace the established roads.
  for x in range(x0-1,x1+2):
   for y in (y0-1,y1+1):
    p=x,y
    if inside(p) and p not in protect and a[idx(p)]==G:a[idx(p)]=SOIL
  for y in range(y0,y1+1):
   for x in (x0-1,x1+1):
    p=x,y
    if inside(p) and p not in protect and a[idx(p)]==G:a[idx(p)]=SOIL
 # Two compact orchard beds in the unused south-west and north-central clearings.
 for x0,y0,x1,y1 in [(8,20,13,24),(26,7,31,12)]:
  for y in range(y0,y1+1):
   for x in range(x0,x1+1):
    p=x,y
    if inside(p) and p not in protect and a[idx(p)]==G and (y in (y0,y1) or x in (x0,x1) or (y-y0)%2==0):a[idx(p)]=SOIL
 assert a.count(T)==old.count(T)
 assert all(a[idx(p)]==old[idx(p)] for p in coords if not inside(p) or p in protect)
 assert all((x&0xfc00)==(y&0xfc00) for x,y in zip(a,old))
 assert all(x==y or (x in (G,T) and y in (G,T,SOIL)) for x,y in zip(old,a))
 print('Route 202:',len(groups),'original crop groups;',changes,'encounter tiles relocated;',sum(x!=y for x,y in zip(a,old)),'terrain tiles changed;',a.count(T),'encounter tiles preserved')
 return struct.pack('<'+'H'*(w*h),*a)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args();b=make()
 if args.apply:P.write_bytes(b);print('APPLIED')
