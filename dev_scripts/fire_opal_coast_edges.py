"""Apply compatible stock sand edges to compact coastal trails."""
from pathlib import Path
import argparse,collections,json,struct,subprocess
BASE='0c6c8d57378ff217ecd57271219a778f6d742ba5'
EDGES={'G...':0x119,'.G..':0x122,'..G.':0x129,'...G':0x120,'GG..':0x11a,'G..G':0x118,'.GG.':0x12a,'..GG':0x128}
GRASS={0x3001,0x3002,0x3004,0x300d}
def original(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def words(b):return struct.unpack('<'+'H'*(len(b)//2),b)
def make():
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 attrs=words(Path('data/tilesets/primary/fire_opal_coast/metatile_attributes.bin').read_bytes())
 assert all(attrs[k]==attrs[0x121] for k in EDGES.values())
 out={}
 for n in (206,209):
  d=json.loads(Path(f'data/maps/FireOpalRoute{n}/map.json').read_bytes());l=ls[d['layout']];assert l['primary_tileset']=='gTileset_FireOpalCoast'
  w,h=l['width'],l['height'];p=Path(l['blockdata_filepath']);old=words(original(p));a=list(old)
  ev={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
  counts=collections.Counter()
  for y in range(2,h-2):
   for x in range(2,w-2):
    i=y*w+x
    if old[i]!=0x3121 or (x,y) in ev:continue
    mask=''.join('G' if old[(y+dy)*w+x+dx] in GRASS else '.' for dx,dy in ((0,-1),(1,0),(0,1),(-1,0)))
    if mask in EDGES:
     a[i]=0x3000|EDGES[mask];counts[mask]+=1
  assert counts
  assert all((x&0xfc00)==(y&0xfc00) and (x==y or attrs[x&1023]==attrs[y&1023]) for x,y in zip(old,a))
  assert all(a[y*w+x]==old[y*w+x] for x,y in ev)
  assert a.count(0x3124)==old.count(0x3124)
  print(n,'softened path border tiles',sum(counts.values()),dict(counts))
  out[p]=struct.pack('<'+'H'*(w*h),*a)
 return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==original(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
