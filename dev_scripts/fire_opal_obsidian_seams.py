"""Original obsidian seam artwork and a scenic mineral deposit in existing blocked rock."""
from pathlib import Path
import argparse,collections,io,json,struct,subprocess
from PIL import Image,ImageDraw
BASE='c6b4eac1b92f77362bb054c44e0d9c6b48f2ef12'
ROOT=Path('data/tilesets');T=ROOT/'primary/fire_opal_volcanic'
MAP=Path('data/layouts/FireOpalRoute208/map.bin')
SCRIPT=Path('data/maps/FireOpalRoute208/scripts.inc')
META=0x1e3
SLOTS=(1,15,26,31)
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
 targets={k for k,d in maps.items() if ls[d['layout']]['primary_tileset']=='gTileset_FireOpalVolcanic'}
 linked=targets|{c['map'] for k in targets for c in maps[k].get('connections') or []}
 used={v&1023 for v in m}
 for k in linked:
  l=ls[maps[k]['layout']];folder=l['secondary_tileset'].removeprefix('gTileset_').lower().replace('evergrande','ever_grande')
  used.update(v&1023 for v in words((ROOT/'secondary'/folder/'metatiles.bin').read_bytes()))
  for key in ('blockdata_filepath','border_filepath'):
   if key in l:
    path=Path(l[key]); data=original(path) if path==MAP else path.read_bytes()
    assert META not in {v&1023 for v in words(data)}
 assert not used.intersection(SLOTS)
 # Start with the actual native dark volcanic wall texture.
 art=Image.new('P',(16,16));art.putpalette(im.getpalette())
 for j,v in enumerate(m[0x71*8:0x71*8+4]):
  assert v>>12==3
  k=v&1023;part=im.crop((k%16*8,k//16*8,k%16*8+8,k//16*8+8))
  if v&1024:part=part.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  if v&2048:part=part.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  art.paste(part,((j%2)*8,(j//2)*8))
 dr=ImageDraw.Draw(art)
 # Jagged glossy volcanic glass, distinct from the regular cliff strata.
 dr.polygon([(1,14),(3,10),(5,10),(7,5),(10,4),(12,0),(15,1),(12,7),(10,9),(8,13),(5,15)],fill=8)
 dr.polygon([(3,13),(5,10),(7,10),(9,5),(12,4),(13,1),(14,1),(11,7),(9,8),(7,13)],fill=13)
 dr.line([(4,12),(6,11),(8,6),(10,5),(12,2)],fill=10,width=1)
 dr.line([(7,14),(9,11),(11,10)],fill=11,width=1)
 dr.point([(6,10),(12,3)],fill=9)
 for j,k in enumerate(SLOTS):
  x,y=k%16*8,k//16*8
  assert len(set(im.crop((x,y,x+8,y+8)).getdata()))==1
  px,py=j%2*8,j//2*8;im.paste(art.crop((px,py,px+8,py+8)),(x,y))
 m[META*8:META*8+8]=[0x3000|k for k in SLOTS]+[0]*4
 attrs[META]=attrs[0x71]
 assert all(x==y for i,(x,y) in enumerate(zip(m,oldm)) if i//8!=META)
 assert all(x==y for i,(x,y) in enumerate(zip(attrs,olda)) if i!=META)
 d=maps['MAP_FIRE_OPAL_ROUTE208'];l=ls[d['layout']];w,h=l['width'],l['height'];old=words(original(MAP));a=old[:]
 events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
 def adj(p):x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
 def walk(p):x,y=p;return 0<=x<w and 0<=y<h and not a[y*w+x]&0xc00
 def rock(p):
  x,y=p;return 3<=x<w-3 and 3<=y<h-3 and a[y*w+x]==0x471 and p not in events
 # Three short mineral veins at the western landmark, central ridge and eastern escarpment.
 # Only substitute solid middle cliff tiles, never cliff edges or walkable land.
 clusters=[((5,16),(6,17),(7,18)),((20,16),(21,17),(22,18),(23,19)),((34,4),(35,5),(36,6),(37,7),(38,8))]
 placed=[]
 for cluster in clusters:
  chosen=[]
  for x,y in cluster:
   options=[(x+dx,y+dy) for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1))]
   options=[p for p in options if rock(p) and p not in placed]
   if not options:continue
   p=options[0];xx,yy=p;a[yy*w+xx]=(a[yy*w+xx]&~1023)|META;placed.append(p);chosen.append(p)
  assert len(chosen)>=2,(cluster,chosen)
  print('Obsidian vein',chosen)
 assert len(placed)>=7 and all((x&0xfc00)==(y&0xfc00) for x,y in zip(a,old))
 assert all(x==y or (x==0x471 and y&1023==META) for x,y in zip(old,a))
 s=original(SCRIPT).decode()
 line='Dark stones along the trail'
 assert s.count(line)==1
 s=s.replace(line,'Glossy obsidian veins here')
 b=io.BytesIO();im.save(b,format='PNG')
 print('PASS',len(placed),'original obsidian deposits; unchanged collision, metatile behavior, events, and all other maps')
 return {mp:struct.pack('<4096H',*m),ap:struct.pack('<512H',*attrs),tp:b.getvalue(),MAP:struct.pack('<'+'H'*(w*h),*a),SCRIPT:s.encode()}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');args=p.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==original(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
