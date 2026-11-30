"""Original cactus scenery for Route 201, using isolated canyon graphics."""
from pathlib import Path
import argparse,collections,io,json,struct,subprocess
from PIL import Image,ImageDraw
BASE='31638e0bd8e14826abcc4b4da44683dd4b36c0aa'
ROOT=Path('data/tilesets');T=ROOT/'primary/fire_opal_canyon'
MAP=Path('data/layouts/FireOpalRoute201/map.bin')
META=0x1e3;SLOTS=(26,31,39,42)
def original(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def words(b):return list(struct.unpack('<'+'H'*(len(b)//2),b))
def make():
 mp=T/'metatiles.bin';ap=T/'metatile_attributes.bin';tp=T/'tiles.png'
 m=words(original(mp));attrs=words(original(ap));oldm=m[:];olda=attrs[:]
 im=Image.open(io.BytesIO(original(tp)));assert im.mode=='P' and im.size==(128,256)
 assert len(set(m[META*8:META*8+8]))==1 and attrs[META]==0
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 maps={}
 for p in Path('data/maps').glob('*/map.json'):
  d=json.loads(p.read_bytes());maps[d['id']]=d
 targets={k for k,d in maps.items() if ls[d['layout']]['primary_tileset']=='gTileset_FireOpalCanyon'}
 linked=targets|{c['map'] for k in targets for c in maps[k].get('connections') or []}
 used={v&1023 for v in m}
 for k in linked:
  l=ls[maps[k]['layout']];folder=l['secondary_tileset'].removeprefix('gTileset_').lower().replace('evergrande','ever_grande')
  used.update(v&1023 for v in words((ROOT/'secondary'/folder/'metatiles.bin').read_bytes()))
  for key in ('blockdata_filepath','border_filepath'):
   if key in l:
    p=Path(l[key]);b=original(p) if p==MAP else p.read_bytes()
    assert META not in {v&1023 for v in words(b)}
 assert not used.intersection(SLOTS)
 art=Image.new('P',(16,16),0);art.putpalette(im.getpalette());dr=ImageDraw.Draw(art)
 # Ground shadow and silhouette: upright saguaro with asymmetrical arms.
 dr.ellipse((2,12,14,15),fill=15)
 dr.rounded_rectangle((6,0,10,14),radius=2,fill=4)
 dr.line([(3,5),(3,9),(7,9)],fill=4,width=3)
 dr.line([(12,4),(12,8),(9,8)],fill=4,width=3)
 dr.rounded_rectangle((7,1,9,13),radius=1,fill=3)
 dr.line([(3,5),(3,8),(6,8)],fill=3,width=1)
 dr.line([(12,4),(12,7),(10,7)],fill=3,width=1)
 dr.line([(7,2),(7,12)],fill=2,width=1)
 dr.point([(8,3),(9,6),(8,10),(3,6),(12,5)],fill=1)
 for j,k in enumerate(SLOTS):
  x,y=k%16*8,k//16*8;assert len(set(im.crop((x,y,x+8,y+8)).getdata()))==1
  px,py=j%2*8,j//2*8;im.paste(art.crop((px,py,px+8,py+8)),(x,y))
 m[META*8:META*8+8]=m[0x121*8:0x121*8+4]+[0x2000|k for k in SLOTS]
 attrs[META]=attrs[4]
 assert all(x==y for i,(x,y) in enumerate(zip(m,oldm)) if i//8!=META)
 assert all(x==y for i,(x,y) in enumerate(zip(attrs,olda)) if i!=META)
 d=maps['MAP_FIRE_OPAL_ROUTE201'];l=ls[d['layout']];w,h=l['width'],l['height'];old=words(original(MAP));a=old[:]
 events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
 def adj(p):x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
 protect=events|{q for p in events for q in adj(p)}
 def walk(p):x,y=p;return 0<=x<w and 0<=y<h and not a[y*w+x]&0xc00
 gates={(x,y) for y in range(h) for x in range(w) if (x in (0,w-1) or y in (0,h-1)) and walk((x,y))}
 def reach():
  s=set(gates);q=collections.deque(gates)
  while q:
   for z in adj(q.popleft()):
    if z not in s and z not in events and walk(z):s.add(z);q.append(z)
  return s
 initial=reach();placed=[]
 for x,y in [(12,7),(7,15),(13,16),(16,14),(19,16),(19,20),(24,23),(8,29),(10,32),(20,34),(24,36),(6,43),(12,45),(20,48),(25,51)]:
  options=[(x+dx,y+dy) for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,1))]
  for p in options:
   xx,yy=p
   if not(3<=xx<w-3 and 3<=yy<h-3) or p in protect or p in placed:continue
   i=yy*w+xx
   if a[i] not in (0x3001,0x3002,0x3004,0x3121):continue
   if any(abs(xx-u)+abs(yy-v)<2 for u,v in placed):continue
   prev=a[i];a[i]=0x3400|META
   s=reach()
   if gates<=s and all(any(z in s for z in adj(e)) for e in events) and all(p in s or not walk(p) for p in initial):
    placed.append(p);break
   a[i]=prev
 assert len(placed)>=6,placed
 assert all(a[y*w+x]==old[y*w+x] for x,y in protect if 0<=x<w and 0<=y<h)
 assert all(x==y or (x in (0x3001,0x3002,0x3004,0x3121) and y==0x3400|META) for x,y in zip(old,a))
 print('PASS cactus placements',placed,'reachable',len(reach()),'original',len(initial))
 b=io.BytesIO();im.save(b,format='PNG')
 return {mp:struct.pack('<4096H',*m),ap:struct.pack('<512H',*attrs),tp:b.getvalue(),MAP:struct.pack('<'+'H'*(w*h),*a)}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');args=p.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==original(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
