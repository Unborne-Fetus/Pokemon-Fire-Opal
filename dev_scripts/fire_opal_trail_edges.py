"""Apply native trail edge transitions without modifying collision, encounters or events."""
from pathlib import Path
import argparse,struct,json,subprocess,importlib.util
BASE='b848b7e7a398704ef85fcc15f8b5dc4559268b4f'
ROUTES=(202,203,204,205,207,208,210,211,212)
EDGE={'.PP.':0x1d0,'.PPP':0x1d1,'..PP':0x1d2,'PPP.':0x1d8,'P.PP':0x1da,'PP..':0x1e0,'PP.P':0x1e1,'P..P':0x1e2}
FLOOR={0x3001,0x3002,0x3004,0x300d,0x3015}
def baseline(p,n):
 if n in (204,211):
  spec=importlib.util.spec_from_file_location('entrances','dev_scripts/fire_opal_entrance_polish.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  bp,b=m.make(n);assert bp==p;return b
 return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def make(n,ls):
 name=f'FireOpalRoute{n}';d=json.loads(Path(f'data/maps/{name}/map.json').read_bytes());l=ls[d['layout']];w,h=l['width'],l['height'];p=Path(l['blockdata_filepath']);b=baseline(p,n);a=list(struct.unpack('<'+'H'*(w*h),b));old=a[:]
 folder={'gTileset_General':'general','gTileset_FireOpalHighland':'fire_opal_highland','gTileset_FireOpalVolcanic':'fire_opal_volcanic'}[l['primary_tileset']]
 at=Path('data/tilesets/primary')/folder/'metatile_attributes.bin';attrs=struct.unpack('<512H',at.read_bytes())
 assert all(attrs[t]==attrs[0x1d9] for t in EDGE.values()),(folder,'attributes')
 events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
 for y in range(2,h-2):
  for x in range(2,w-2):
   i=y*w+x
   if old[i]!=0x31d9 or (x,y) in events:continue
   ns=[old[(y+dy)*w+x+dx] for dx,dy in ((0,-1),(1,0),(0,1),(-1,0))]
   if not all(t==0x31d9 or t in FLOOR for t in ns):continue
   mask=''.join('P' if t==0x31d9 else '.' for t in ns)
   if mask in EDGE:a[i]=(old[i]&~1023)|EDGE[mask]
 assert all((x&0xfc00)==(y&0xfc00) for x,y in zip(a,old))
 assert all(x==y or (x==0x31d9 and y&1023 in EDGE.values()) for x,y in zip(old,a))
 print(name,'native trail borders',sum(x!=y for x,y in zip(a,old)))
 return p,struct.pack('<'+'H'*(w*h),*a),b
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args()
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 out=[make(n,ls) for n in ROUTES]
 if args.apply:
  for p,b,old in out:assert p.read_bytes()==old,p
  for p,b,old in out:p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
