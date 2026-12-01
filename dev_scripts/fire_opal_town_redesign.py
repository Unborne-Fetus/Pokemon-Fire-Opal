"""Authored settlement circulation and landscaping, preserving buildings and events."""
from pathlib import Path
from collections import deque
import argparse,json,struct,subprocess
BASE="2d61773123612d40a1f3f235599f472935691698"
G=0x3001; F=0x3004; S=0x3121; B=0x3124; P=0x3111; T=0x31d9
TREE=((0x5d4,0x5d5),(0x5dc,0x5dd),(0x5e4,0x5e5))
# Street centerlines use orthogonal segments. Plazas and gardens are individually authored.
DESIGNS={
'PuebloCandela':dict(base=B,road=T,streets=[
 (1,[(20,0),(20,10),(20,16),(20,25),(20,27)]),
 (1,[(0,17),(10,17),(20,17)]),
 (0,[(10,9),(34,9),(34,8)]),
 (0,[(15,8),(15,9)]),(0,[(27,8),(27,9)]),
 (0,[(20,24),(27,24),(27,21),(24,21)]),
 (0,[(10,17),(10,25),(20,25)])],
 plazas=[(17,14,23,19),(16,24,24,26)],
 gardens=[(3,20,8,26),(26,25,32,27),(23,2,30,3)],
 groves=[(4,22),(28,25)]),
'OasisLucero':dict(base=S,road=P,streets=[
 (1,[(21,35),(21,27),(20,27),(20,17),(20,10)]),
 (1,[(4,8),(4,10),(28,10),(28,8)]),
 (0,[(16,8),(16,10)]),(0,[(7,16),(7,18),(19,18)]),
 (0,[(23,17),(29,17),(29,18),(25,18),(25,26),(21,26)]),
 (0,[(20,29),(8,29),(8,25)])],
 plazas=[(16,14,24,17)],
 gardens=[(3,20,8,24),(11,2,12,6),(25,19,33,26),(10,30,15,33),(34,9,39,10)],
 groves=[(11,20),(26,21),(33,27)]),
'CiudadEspiga':dict(base=G,road=P,streets=[
 (1,[(45,18),(24,18),(24,10)]),
 (1,[(4,8),(4,9),(37,9),(37,8)]),
 (0,[(18,8),(18,9)]),(0,[(30,8),(30,9)]),
 (0,[(24,20),(24,27),(12,27),(12,23)]),
 (0,[(24,27),(37,27),(37,24)]),
 (0,[(18,16),(24,16)])],
 plazas=[(20,14,28,20)],
 gardens=[(12,30,21,33),(27,30,36,33),(29,12,33,14),(32,21,35,24)],
 groves=[(12,30),(19,31),(28,30),(35,30)]),
'SierraNival':dict(base=G,road=P,streets=[
 (1,[(22,0),(22,10),(22,18),(22,29),(22,39)]),
 (1,[(0,20),(14,20),(14,18),(22,18)]),
 (0,[(4,8),(4,10),(35,10),(35,8)]),
 (0,[(17,8),(17,10)]),(0,[(29,8),(29,10)]),
 (0,[(22,17),(28,17),(35,17)]),
 (0,[(22,24),(15,24),(15,22)]),
 (0,[(22,29),(32,29),(32,27)]),
 (0,[(22,29),(8,29),(8,27)])],
 plazas=[(16,15,27,19)],
 gardens=[(5,21,10,23),(28,30,35,31),(34,12,39,12)],
 groves=[(4,21),(12,25),(35,29),(38,33),(24,12)])
}

DESIGNS.update({
'CiudadNeblina':dict(base=G,road=T,streets=[
 (1,[(22,0),(22,11),(22,20),(22,30),(22,39)]),
 (0,[(4,8),(4,10),(35,10),(35,8)]),
 (0,[(17,8),(17,10)]),(0,[(29,8),(29,10)]),
 (0,[(5,17),(10,17),(10,19),(22,19),(36,19),(36,17)]),
 (0,[(22,29),(11,29),(11,26)]),
 (0,[(22,29),(35,29),(35,25)]),
 (0,[(22,33),(15,33)])],
 plazas=[(18,16,27,21)],
 gardens=[(3,27,8,33),(12,20,16,22),(29,22,37,26),(26,32,37,37),(29,11,36,12)],
 groves=[(5,29),(13,21),(30,24),(34,32),(27,35),(10,34)]),
'CiudadCantera':dict(base=G,road=0x32bb,streets=[
 (1,[(25,0),(25,11),(25,21),(49,21)]),
 (0,[(4,8),(4,10),(9,10),(9,11),(42,11),(42,9)]),
 (0,[(20,8),(20,11)]),(0,[(32,8),(32,11)]),
 (0,[(25,22),(25,31),(25,37),(7,37)]),
 (0,[(25,31),(42,31),(42,37)]),
 (0,[(5,19),(10,19),(10,23),(25,23)]),
 (0,[(42,19),(42,21)])],
 plazas=[(21,16,31,24)],
 gardens=[(12,32,20,39),(30,33,38,39),(32,13,39,16),(33,26,38,29)],
 groves=[(13,33),(19,35),(30,33),(36,36)],
 rocks=[(8,26),(35,27),(45,26)]),
'CiudadObsidia':dict(base=G,road=0x32bb,streets=[
 (1,[(28,0),(28,12),(28,22),(28,34),(28,45)]),
 (0,[(4,8),(4,11),(11,11),(11,12),(48,12),(48,9)]),
 (0,[(23,8),(23,12)]),(0,[(35,8),(35,12)]),
 (0,[(28,20),(14,20),(14,21),(5,21)]),
 (0,[(28,22),(42,22),(42,21),(48,21)]),
 (0,[(14,20),(14,34),(28,34),(43,34),(43,22)]),
 (0,[(28,42),(6,42)]),(0,[(28,42),(49,42)])],
 plazas=[(24,17,33,24),(24,32,32,35)],
 gardens=[(17,15,20,19),(35,15,38,19),(17,26,20,31),(35,26,38,31)],
 groves=[], rocks=[(7,26),(8,30),(45,27),(45,31),(19,27),(34,28)])
})



DESIGNS.update({
'BahiaDorada':dict(base=B,road=P,streets=[
 (1,[(0,19),(24,19),(47,19)]),(0,[(4,8),(4,10),(39,10),(39,8)]),
 (0,[(19,8),(19,10)]),(0,[(31,8),(31,10)]),(0,[(24,10),(24,16)]),
 (0,[(24,21),(24,29),(30,29),(30,31)]),(0,[(14,19),(14,28),(8,28)]),
 (0,[(36,19),(36,29),(41,29)]),(0,[(4,16),(12,16),(12,19)])],
 plazas=[(20,15,29,21),(20,27,27,30)],gardens=[(5,22,10,26),(29,23,34,27),(39,22,44,25),(5,2,8,2),(32,11,35,15)],
 groves=[(5,23),(30,24),(40,23),(16,12)]),
'PasoVentoso':dict(base=G,road=T,streets=[
 (1,[(20,0),(20,10),(20,17),(0,17)]),(0,[(13,7),(13,9),(20,9)]),
 (0,[(6,9),(6,10),(13,10),(13,9)]),(0,[(20,17),(20,24),(10,24),(10,29),(6,29)]),
 (0,[(20,24),(29,24),(29,20),(25,20)]),(0,[(20,22),(14,22),(12,22)])],
 plazas=[(17,13,25,19)],gardens=[(3,20,9,23),(24,26,35,31),(26,7,35,10),(7,2,10,3)],
 groves=[(4,21),(24,28),(33,26),(30,8)]),
'PuertoEstela':dict(base=B,road=P,streets=[
 (1,[(24,37),(24,19),(47,19)]),(0,[(8,7),(8,10),(39,10),(39,8)]),
 (0,[(20,8),(20,10)]),(0,[(31,8),(31,10)]),
 (0,[(24,16),(24,10)]),(0,[(24,19),(12,19),(12,26)]),
 (0,[(24,28),(24,33),(18,33)]),(0,[(24,33),(33,33)]),
 (0,[(35,19),(35,26),(39,26)]),(0,[(24,24),(21,24)])],
 plazas=[(18,15,30,21),(21,25,27,29)],gardens=[(7,11,10,15),(14,27,17,29),(26,30,28,34),(40,23,45,27),(35,11,39,14)],
 groves=[(7,12),(14,27),(40,23),(35,11)]),
'PuertoVigia':dict(base=B,road=P,streets=[
 (1,[(0,20),(25,20),(35,20)]),(0,[(4,8),(4,10),(10,10),(10,11),(34,11),(34,9)]),
 (0,[(41,8),(41,10),(34,10),(34,11)]),(0,[(4,17),(4,20)]),
 (0,[(25,18),(25,11)]),(0,[(25,20),(25,29),(36,29),(36,20)]),
 (0,[(25,29),(12,29),(12,24),(6,24)]),(0,[(25,29),(25,34)])],
 plazas=[(19,16,31,22),(21,30,29,34)],gardens=[(7,23,10,27),(14,24,19,28),(30,25,34,28),(39,23,45,28),(42,11,45,13)],
 groves=[(15,25),(30,25),(40,24),(43,26),(10,3)]),
'IslaCobriza':dict(base=B,road=P,streets=[
 (1,[(24,17),(24,25),(24,32)]),(0,[(14,7),(14,9),(24,9),(32,9)]),
 (0,[(24,9),(24,17)]),(0,[(39,17),(39,19),(24,19),(12,19),(12,26)]),
 (0,[(24,25),(36,25),(36,34),(39,34)]),(0,[(24,32),(18,32),(18,35)]),
 (0,[(24,32),(31,32),(31,35)])],
 plazas=[(18,16,29,22),(20,24,27,27)],gardens=[(8,14,11,17),(16,10,19,14),(28,11,33,14),(8,27,13,30),(15,26,19,29),(37,21,40,24)],
 groves=[(8,14),(16,11),(28,11),(9,27),(16,26),(37,21)]),
'IslaLaurel':dict(base=G,road=T,streets=[
 (1,[(23,22),(23,14),(23,10)]),(0,[(23,22),(15,22),(15,18)]),
 (0,[(23,22),(23,32),(15,32),(15,35)]),(0,[(23,32),(35,32),(35,34)]),
 (0,[(23,10),(13,10),(13,12)]),(0,[(23,10),(34,10),(34,13)])],
 plazas=[(18,18,27,24),(20,12,26,16)],gardens=[(8,12,13,15),(30,12,35,16),(9,23,12,25),(17,33,21,37),(29,33,34,37)],
 groves=[(8,12),(30,12),(10,23),(17,34),(32,34),(18,4),(32,5),(39,11)]),
'IslaCorona':dict(base=B,road=P,streets=[
 (1,[(24,22),(24,10),(33,10),(33,9)]),
 (0,[(39,19),(36,19),(36,22),(24,22)]),
 (0,[(24,22),(24,33),(16,33),(16,39)]),
 (0,[(24,33),(33,33),(33,39)]),
 (0,[(24,10),(13,10),(13,13)]),(0,[(24,15),(34,15),(34,19)]),
 (0,[(24,25),(32,25),(32,31),(24,31)])],
 plazas=[(19,18,29,24),(21,30,28,34)],gardens=[(8,13,15,15),(27,12,32,14),(8,23,15,27),(28,26,35,30),(11,31,15,34)],
 groves=[(9,13),(10,24),(28,26),(33,28),(18,12),(12,31)])
})
ARRIVALS={'PuebloCandela':[(20,17)],'OasisLucero':[(21,18)],'CiudadEspiga':[(23,18)],'PuertoEstela':[(24,19)],'PuertoVigia':[(25,20)],'IslaCobriza':[(24,20)],'IslaLaurel':[(23,22)],'IslaCorona':[(24,22)]}


def read(p):return json.loads(p.read_bytes())
def words(b):return list(struct.unpack('<'+'H'*(len(b)//2),b))
def neighbors(p):
 x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
def flood(a,w,h,origin,blocked=()):
 blocked=set(blocked)
 def walk(p):
  x,y=p;return 0<=x<w and 0<=y<h and p not in blocked and not(a[y*w+x]&0xc00)
 if not walk(origin):return set()
 seen={origin};q=deque(seen)
 while q:
  for p in neighbors(q.popleft()):
   if p not in seen and walk(p):seen.add(p);q.append(p)
 return seen
def line(points):
 for (x,y),(xx,yy) in zip(points,points[1:]):
  assert x==xx or y==yy,(x,y,xx,yy)
  for v in range(min(x,xx),max(x,xx)+1):
   for z in range(min(y,yy),max(y,yy)+1):yield v,z
def make(name,cfg,layouts):
 d=read(Path('data/maps')/('FireOpal'+name)/'map.json');l=layouts[d['layout']];w,h=l['width'],l['height'];p=Path(l['blockdata_filepath'])
 raw=subprocess.check_output(['git','show',BASE+':'+p.as_posix()]);old=words(raw);a=old[:]
 base,road=cfg['base'],cfg['road'];plain={base,road}
 ev={(e['x'],e['y']) for k in ['object_events','bg_events','warp_events','coord_events'] for e in d.get(k,[])}
 objects={(e['x'],e['y']) for e in d['object_events']}
 doors={(e['x'],e['y']+1) for e in d['warp_events']}
 keep=ev|doors
 gates={(x,y) for y in range(h) for x in range(w) if (x in (0,w-1) or y in (0,h-1)) and not old[y*w+x]&0xc00}
 # Retain the entire four-tile connection lip, not merely the outer boundary.
 editable={(x,y) for y in range(3,h-3) for x in range(3,w-3) if old[y*w+x] in plain and (x,y) not in keep}
 street=set()
 for radius,points in cfg['streets']:
  for x,y in line(points):
   street.update((x+dx,y+dy) for dx in range(-radius,radius+1) for dy in range(-radius,radius+1))
 for x1,y1,x2,y2 in cfg['plazas']:
  street.update((x,y) for y in range(y1,y2+1) for x in range(x1,x2+1))
 # Make sure every door apron is tied into its street, including shop frontage.
 street|=doors
 for x,y in editable:a[y*w+x]=road if (x,y) in street else base
 # Native ground and floral beds; no encounter grass is introduced.
 garden=set()
 for x1,y1,x2,y2 in cfg['gardens']:
  for y in range(y1,y2+1):
   for x in range(x1,x2+1):
    if (x,y) not in editable or (x,y) in street:continue
    if name=='OasisLucero' and (x,y) not in {(xx,yy) for yy in range(y1,y2+1) for xx in range(x1,x2+1) if (xx-x1 not in (0,x2-x1) or yy-y1 not in (0,y2-y1))}:continue
    a[y*w+x]=F if (x+y)%3==0 and (y in (y1,y2) or x in (x1,x2)) else G;garden.add((x,y))
 groves=0
 for x,y in cfg['groves']:
  cells={(x+i,y+j) for j in range(3) for i in range(2)}
  if not cells<=editable or cells&street or cells&{q for e in keep for q in neighbors(e)}:continue
  for j,row in enumerate(TREE):
   for i,v in enumerate(row):a[(y+j)*w+x+i]=v
  groves+=1
 for x,y in cfg.get('rocks',[]):
  cells={(x+i,y+j) for j in range(2) for i in range(3)}
  if not cells<=editable or cells&street or any(a[yy*w+xx] not in plain for xx,yy in cells):continue
  if cells&{q for e in keep for q in neighbors(e)}:continue
  for j,row in enumerate(((0x470,0x471,0x472),(0x478,0x479,0x47a))):
   for i,v in enumerate(row):a[(y+j)*w+x+i]=v
 arrivals=set(ARRIVALS.get(name,[]))
 # Match the adjoining route's four-tile entrance, retaining the native border.
 pre_seam=struct.pack('<'+'H'*len(a),*a)
 seam=set()
 opposite={'up':'down','down':'up','left':'right','right':'left'}
 maps={q['id']:q for path in Path('data/maps').glob('FireOpal*/map.json') for q in [read(path)]}
 def edge_point(side,index,depth,W,H):
  return (index,depth if side=='up' else H-1-depth) if side in ('up','down') else (depth if side=='left' else W-1-depth,index)
 for c in d.get('connections') or []:
  target=maps[c['map']];z=layouts[target['layout']];tw,th=z['width'],z['height'];ta=words(Path(z['blockdata_filepath']).read_bytes())
  side=c['direction'];other=opposite[side];n=w if side in ('up','down') else h;tn=tw if other in ('up','down') else th
  source={i for i in range(n) if not old[edge_point(side,i,0,w,h)[1]*w+edge_point(side,i,0,w,h)[0]]&0xc00}
  wanted={i+c['offset'] for i in range(tn) if not ta[edge_point(other,i,0,tw,th)[1]*tw+edge_point(other,i,0,tw,th)[0]]&0xc00}
  assert wanted<=source and len(wanted)==4 and len(source-wanted)==1,(name,side,source,wanted)
  extra=next(iter(source-wanted))
  neighbor=extra+1 if extra==max(source) else extra-1
  assert 0<=neighbor<n and neighbor not in source,(name,side,neighbor)
  for depth in (0,1):
   x,y=edge_point(side,extra,depth,w,h);xx,yy=edge_point(side,neighbor,depth,w,h)
   assert old[yy*w+xx]&0xc00 and (x,y) not in keep,(name,side,depth)
   a[y*w+x]=old[yy*w+xx];seam.add((x,y))
  gates.remove(edge_point(side,extra,0,w,h))
  actual={i for i in range(n) if not a[edge_point(side,i,0,w,h)[1]*w+edge_point(side,i,0,w,h)[0]]&0xc00}
  assert actual==wanted,(name,side,actual,wanted)
 origin=min(gates) if gates else min(arrivals or doors)
 before=flood(old,w,h,origin,objects);after=flood(a,w,h,origin,objects)
 assert gates<=after,(name,'disconnected gate',gates-after)
 assert arrivals<=after,(name,'unreachable scripted arrival',arrivals-after)
 assert doors<=after,(name,'unreachable door',doors-after)
 assert all(any(q in after for q in neighbors(e)) for e in ev),(name,'unreachable event')
 assert all(old[y*w+x]==a[y*w+x] for x,y in keep),(name,'event/door tile changed')
 assert all(old[i]==v for i,v in enumerate(a) if (i%w,i//w) not in editable|seam),(name,'changed protected tile')
 assert all(old.count(v)==a.count(v) for v in (0x300d,0x3015,0x1570)),(name,'encounter or water changed')
 print(name,'tiles changed',sum(u!=v for u,v in zip(old,a)),'landscaped',len(garden),'groves',groves,'seam tiles',len(seam),'gates',len(gates),'doors',len(doors),'reachable',len(before),'->',len(after))
 result=struct.pack('<'+'H'*len(a),*a)
 assert p.read_bytes() in (raw,pre_seam,result),(name,'local map differs from baseline and intended output')
 return p,result
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 layouts={l['id']:l for l in read(Path('data/layouts/layouts.json'))['layouts']}
 out=[make(n,c,layouts) for n,c in DESIGNS.items()]
 if args.apply:
  for p,b in out:
   if p.read_bytes()!=b:p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED')
if __name__=='__main__':main()
