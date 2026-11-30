"""Add a scenic native lava basin inside an already blocked foothill massif."""
from pathlib import Path
import json,struct,subprocess,argparse,collections
BASE='bcb1811f792fd10a74ab3ba37127ae22ef62c026'
P=Path('data/layouts/FireOpalRoute212/map.bin')
S=Path('data/maps/FireOpalRoute212/scripts.inc')
def old(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def make():
 d=json.loads(Path('data/maps/FireOpalRoute212/map.json').read_bytes());assert d['id']=='MAP_FIRE_OPAL_ROUTE212'
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']};l=ls[d['layout']];w,h=l['width'],l['height']
 assert l['secondary_tileset']=='gTileset_Lavaridge'
 a=list(struct.unpack('<'+'H'*(w*h),old(P)));before=a[:]
 # Native stock Mt Chimney molten core and flecked magma tiles.
 # A tapered basin occupies the interior of the existing central rock mass.
 changes={(x,y):0x6bd for y,xs in [(12,range(18,21)),(13,range(17,22)),(14,range(18,21))] for x in xs}
 for spot in ((19,12),(18,13),(20,13),(19,14)):changes[spot]=0x61c
 for (x,y),v in changes.items():
  i=y*w+x;assert a[i]&0xc00 and a[i]&1023 in range(0x68,0x90),(x,y,hex(a[i]))
  assert (x,y) not in {(o['x'],o['y']) for o in d['object_events']+d['bg_events']}
  # Retain all collision and elevation bits from the old rock.
  a[i]=(a[i]&~1023)|(v&1023)
 assert all((x&0xfc00)==(y&0xfc00) for x,y in zip(a,before))
 assert all(x==y or x&0xc00 for x,y in zip(a,before))
 s=old(S).decode('utf-8')
 line='The foothill trail ends here.\\lObsidia lies to the south.'
 assert s.count(line)==1
 s=s.replace(line,'A glowing basin lies below.\\lObsidia lies to the south.')
 print('Cinder Lookout basin:',len(changes),'blocked native lava tiles; collision and events unchanged')
 return {P:struct.pack('<'+'H'*(w*h),*a),S:s.encode('utf-8')}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==old(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED')
