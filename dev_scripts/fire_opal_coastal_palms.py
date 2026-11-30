"""Original coastal palm scenery replacing complete native tree stamps."""
from pathlib import Path
import argparse,io,json,struct,subprocess,collections
from PIL import Image,ImageDraw
BASE='31638e0bd8e14826abcc4b4da44683dd4b36c0aa'
ROOT=Path('data/tilesets');T=ROOT/'primary/fire_opal_coast'
IDS=(0x2a,0x5c,0x135,0x13f,0x1a2,0x1b6)
OLD=(0x5d4,0x5d5,0x5dc,0x5dd,0x5e4,0x5e5)
def original(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def words(b):return list(struct.unpack('<'+'H'*(len(b)//2),b))
def make():
 mp=T/'metatiles.bin';ap=T/'metatile_attributes.bin';tp=T/'tiles.png'
 m=words(original(mp));attrs=words(original(ap));oldm=m[:];olda=attrs[:]
 im=Image.open(io.BytesIO(original(tp)));assert im.mode=='P' and im.size==(128,256)
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 maps={}
 for p in Path('data/maps').glob('*/map.json'):
  d=json.loads(p.read_bytes());maps[d['id']]=d
 targets={k for k,d in maps.items() if ls[d['layout']]['primary_tileset']=='gTileset_FireOpalCoast'}
 linked=targets|{c['map'] for k in targets for c in maps[k].get('connections') or []}
 used={v&1023 for v in m};usedmeta=set()
 for k in linked:
  l=ls[maps[k]['layout']];folder=l['secondary_tileset'].removeprefix('gTileset_').lower().replace('evergrande','ever_grande')
  used.update(v&1023 for v in words((ROOT/'secondary'/folder/'metatiles.bin').read_bytes()))
  for key in ('blockdata_filepath','border_filepath'):
   if key in l:
    p=Path(l[key]);b=original(p) if k in targets and key=='blockdata_filepath' else p.read_bytes()
    usedmeta.update(v&1023 for v in words(b))
 assert not usedmeta.intersection(IDS)
 for k in IDS:assert len(set(m[k*8:k*8+8]))==1 and attrs[k]==0
 slots=[i for i in range(55,416) if i not in used and len(set(im.crop((i%16*8,i//16*8,i%16*8+8,i//16*8+8)).getdata()))==1]
 art=Image.new('P',(32,48),0);art.putpalette(im.getpalette());d=ImageDraw.Draw(art)
 # Narrow curved trunk and a broad, drooping crown.
 d.ellipse((7,42,26,47),fill=15)
 d.polygon([(13,43),(18,43),(18,34),(17,25),(19,15),(15,14),(13,25),(14,35)],fill=8)
 d.line([(15,41),(16,34),(15,25),(17,16)],fill=7,width=2)
 for y,x in [(22,16),(27,15),(32,16),(37,16),(41,15)]:d.line((x-1,y,x+2,y-1),fill=6,width=1)
 fronds=[([(17,13),(8,7),(1,11),(0,20),(5,15),(10,12),(16,16)],[(16,14),(9,9),(3,12),(2,17)]), ([(17,13),(6,1),(2,4),(9,6),(15,15)],[(16,13),(8,4),(4,3)]), ([(17,14),(13,1),(18,0),(21,5),(20,13)],[(18,13),(17,5),(17,2)]), ([(18,13),(25,4),(31,6),(30,13),(26,10),(21,16)],[(19,13),(25,7),(29,8)]), ([(18,14),(29,13),(31,19),(31,26),(26,20),(23,17),(18,17)],[(20,15),(27,16),(30,22)]), ([(16,14),(6,16),(2,23),(3,29),(7,23),(11,20),(17,17)],[(15,16),(9,18),(4,25)]), ([(18,15),(24,21),(24,30),(20,24),(16,19)],[(19,18),(22,24)])]
 for poly,line in fronds:
  d.polygon(poly,fill=4);d.line(line,fill=3,width=3);d.line(line,fill=2,width=1)
 d.ellipse((14,12,20,19),fill=8);d.ellipse((15,12,18,15),fill=7);d.point((17,12),fill=5)
 cache={};count=0
 for j,k in enumerate(IDS):
  x0,y0=j%2*16,j//2*16;tiles=[]
  for i in range(4):
   x,y=x0+i%2*8,y0+i//2*8;part=art.crop((x,y,x+8,y+8));data=part.tobytes()
   if not any(data):tiles.append(0);continue
   if data not in cache:
    assert count<len(slots)
    slot=slots[count];count+=1;cache[data]=slot
    im.paste(part,(slot%16*8,slot//16*8))
   tiles.append(0x2000|cache[data])
  # Same grass base as the existing coastal woodland pockets.
  m[k*8:k*8+8]=m[8:12]+tiles;attrs[k]=attrs[4]
 assert all(x==y for i,(x,y) in enumerate(zip(m,oldm)) if i//8 not in IDS)
 assert all(x==y for i,(x,y) in enumerate(zip(attrs,olda)) if i not in IDS)
 out={mp:struct.pack('<4096H',*m),ap:struct.pack('<512H',*attrs)}
 for n in (206,209):
  d=maps[f'MAP_FIRE_OPAL_ROUTE{n}'];l=ls[d['layout']];w,h=l['width'],l['height'];p=Path(l['blockdata_filepath']);old=words(original(p));a=old[:]
  events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
  origins=[]
  for y in range(3,h-4):
   for x in range(3,w-3):
    cells=[(x+i%2,y+i//2) for i in range(6)]
    if tuple(a[v*w+u] for u,v in cells)==OLD and not events.intersection(cells):origins.append((x,y))
  # Alternate tree forms, retaining the dense northern woodland and existing paths.
  chosen=[p for i,p in enumerate(origins) if i%2==0 or p[1]>=h//2]
  assert len(chosen)>=4,(n,origins)
  for x,y in chosen:
   for i,k in enumerate(IDS):
    j=(y+i//2)*w+x+i%2;a[j]=(a[j]&~1023)|k
  assert all((x&0xfc00)==(y&0xfc00) for x,y in zip(a,old))
  assert all(a[y*w+x]==old[y*w+x] for x,y in events)
  assert sum(x!=y for x,y in zip(a,old))==len(chosen)*6
  print(n,'palm groves',chosen,'retained ordinary trees',len(origins)-len(chosen))
  out[p]=struct.pack('<'+'H'*(w*h),*a)
 b=io.BytesIO();im.save(b,format='PNG');out[tp]=b.getvalue()
 print('PASS',count,'reserved graphics slots; six metatiles; unchanged collision and events')
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');args=p.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==original(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
