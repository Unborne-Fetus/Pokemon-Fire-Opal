"""Read-only QA for Fire Opal outdoor routes 201-212."""
from pathlib import Path
from collections import deque
import json,struct,subprocess

from fire_opal_trails import TRAILS, segment

R=Path(__file__).resolve().parents[1]
L=R/'data/layouts';M=R/'data/maps'
layouts={x['id']:x for x in json.loads((L/'layouts.json').read_bytes())['layouts']}
all_maps={}
for p in M.glob('*/map.json'):
 d=json.loads(p.read_bytes());all_maps[d['id']]=(p,d)
def words(p):
 b=p.read_bytes();assert len(b)%2==0,p
 return list(struct.unpack('<'+'H'*(len(b)//2),b))
def passable(a,w,h,p):
 x,y=p
 return 0<=x<w and 0<=y<h and not(a[y*w+x]&0xc00)
def neighbors(p):
 x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def flood(a,w,h,starts):
 q=deque(starts);seen=set(starts)
 while q:
  for p in neighbors(q.popleft()):
   if p not in seen and passable(a,w,h,p):seen.add(p);q.append(p)
 return seen
def boundary(a,w,h):
 return {(x,y) for y in range(h) for x in range(w)
         if (x in (0,w-1) or y in (0,h-1)) and passable(a,w,h,(x,y))}
errors=[];warnings=[];total_events=0;total_gates=0
for n in range(201,213):
 name=f'FireOpalRoute{n}';mp=M/name/'map.json';d=json.loads(mp.read_bytes());l=layouts[d['layout']]
 w,h=l['width'],l['height'];bp=R/l['blockdata_filepath'];a=words(bp)
 def check(ok,msg):
  if not ok:errors.append(f'Route {n}: {msg}')
 check(len(a)==w*h,f'block count {len(a)} != {w*h}')
 check(all((v&0x3ff)<1024 for v in a),'tile index outside 10-bit range')
 events=d.get('object_events',[])+d.get('bg_events',[])+d.get('warp_events',[])+d.get('coord_events',[])
 total_events+=len(events)
 for e in events:
  x,y=e['x'],e['y'];check(0<=x<w and 0<=y<h,f'event out of bounds {(x,y)}')
  if 'script' in e and e.get('type')!='sign' and not passable(a,w,h,(x,y)):
   if not any(passable(a,w,h,q) for q in neighbors((x,y))):
    check(False,f'event has no adjacent walkable tile {(x,y)}')
 for c in d.get('connections',[]):
  check(c.get('map') in all_maps,f'connection target missing {c.get("map")}')
  check(c.get('direction') in ('up','down','left','right'),f'bad connection direction {c}')
  check(isinstance(c.get('offset'),int),f'non-integer connection offset {c}')
  if c.get('map') in all_maps:
   target=all_maps[c['map']][1]
   if not any(x.get('map')==d['id'] for x in target.get('connections',[])):
    warnings.append(f'Route {n}: {c["map"]} has no explicit reciprocal connection')
 for e in d.get('warp_events',[]):
  check(e.get('dest_map') in all_maps,f'warp destination missing {e.get("dest_map")}')
 gates=boundary(a,w,h);total_gates+=len(gates)
 check(bool(gates),'no walkable boundary gates')
 if gates:
  occupied={(o['x'],o['y']) for o in d['object_events']}
  static=a[:]
  for x,y in occupied:
   check(passable(a,w,h,(x,y)),f'object placed on solid ground at {(x,y)}')
   if 0<=x<w and 0<=y<h:static[y*w+x]|=0x400
  reach=flood(static,w,h,{min(gates)})
  isolated={(x,y) for y in range(h) for x in range(w) if passable(static,w,h,(x,y))} - reach
  check(not isolated,f'{len(isolated)} isolated floor tiles with all objects present')
  check(gates<=reach,f'{len(gates-reach)} boundary gates disconnected')
 main,*branches=TRAILS[n];start,end=main[0],main[-1]
 check(passable(a,w,h,start),f'main path start blocked {start}')
 check(passable(a,w,h,end),f'main path end blocked {end}')
 route_reach=flood(a,w,h,{start}) if passable(a,w,h,start) else set()
 if passable(a,w,h,start):
  check(end in route_reach,f'main route start/end disconnected ({start}->{end})')
 path_cells=set()
 for key in ('main','branches'):
  lines=[main] if key=='main' else branches
  for line_index,line in enumerate(lines):
   cells=set()
   for p,q in zip(line,line[1:]):cells.update(segment(p,q))
   path_cells.update(cells)
   blocked=[p for p in cells if not passable(a,w,h,p)]
   check(not blocked,f'{key} path {line_index} has blocked cells {[(p,hex(a[p[1]*w+p[0]])) for p in blocked[:8]]}')
   if route_reach:
    unreachable=[p for p in cells if p not in route_reach]
    check(not unreachable,f'{key} path {line_index} disconnected from main route {unreachable[:8]}')
 item_balls=0
 for e in d.get('object_events',[])+d.get('bg_events',[]):
  p=(e['x'],e['y'])
  if gates:
   check(any(q in reach for q in neighbors(p)),f'event is not reachable from main route {p} {e.get("script")}')
  if e.get('type')=='sign' and 0<=p[0]<w and 0<=p[1]<h:
   check(a[p[1]*w+p[0]]==0x3403,f'missing or walkable sign at {p}')
  if e.get('graphics_id')=='OBJ_EVENT_GFX_ITEM_BALL':
   item_balls+=1
   check(p not in path_cells,f'item ball blocks a walking trail at {p}')
 grass=sum((v&0x3ff) in (0x00d,0x015) for v in a)
 try:
  baseline=subprocess.check_output(['git','show',f'HEAD:{l["blockdata_filepath"]}'],cwd=R)
  old=struct.unpack(f'<{w*h}H',baseline)
  check(all(a[i]==old[i] for i in range(len(a)) if i%w in (0,w-1) or i//w in (0,h-1)),
        'outer map edge differs from HEAD')
  old_grass=sum((v&0x3ff) in (0x00d,0x015) for v in old)
  check(grass==old_grass,f'encounter grass count changed {old_grass}->{grass}')
 except Exception as e:
  warnings.append(f'Route {n}: could not compare encounter grass to HEAD: {e}')
 print(f'ROUTE {n}: {w}x{h}, gates={len(gates)}, events={len(events)}, item_balls={item_balls}, encounter_grass={grass}, connections={len(d.get("connections",[]))}')
print(f'\nSUMMARY routes=12 gates={total_gates} events={total_events} errors={len(errors)} warnings={len(warnings)}')
for e in errors:print('ERROR',e)
for w in warnings:print('WARN',w)
if errors:raise SystemExit(1)
print('ROUTE_QA_PASS')
