"""Place discoverable one-time rewards near optional landmarks using unused native hidden-item flags."""
from pathlib import Path
import argparse,collections,json,re,struct,subprocess
BASE='bcb1811f792fd10a74ab3ba37127ae22ef62c026'
ITEMS={201:'ITEM_SOFT_SAND',202:'ITEM_SITRUS_BERRY',203:'ITEM_ICE_HEAL',204:'ITEM_TINY_MUSHROOM',205:'ITEM_HARD_STONE',206:'ITEM_PEARL',207:'ITEM_BIG_MUSHROOM',208:'ITEM_RED_SHARD',209:'ITEM_HEART_SCALE',210:'ITEM_NEVER_MELT_ICE',211:'ITEM_LEAF_STONE',212:'ITEM_FIRE_STONE'}
F=Path('include/constants/flags.h')
def base(p):return subprocess.check_output(['git','show',BASE+':'+p.as_posix()])
def adj(p):x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
def make():
 out={};s=base(F).decode();items=Path('include/constants/items.h').read_text(encoding='utf-8')
 ls={l['id']:l for l in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
 for n,item in ITEMS.items():
  assert re.search(r'\b'+item+r'\b',items),item
  slot=0x265+n-201;old=f'FLAG_UNUSED_0x{slot:03X}';flag=f'FLAG_HIDDEN_ITEM_FIRE_OPAL_ROUTE{n}'
  found=re.findall(r'^#define\s+'+old+r'\s+0x'+f'{slot:03X}'+r'\s*// Unused Flag\s*$',s,re.M);assert len(found)==1,(old,found)
  hits=subprocess.run(['git','grep','-n','-w',old,BASE,'--','include','src','data','asm'],capture_output=True,text=True,check=True).stdout.splitlines()
  assert len(hits)==1,(old,hits)
  s=s.replace(found[0],f'#define {flag} (FLAG_HIDDEN_ITEMS_START + 0x{slot-0x1f4:02X})\n')
  p=Path(f'data/maps/FireOpalRoute{n}/map.json');d=json.loads(base(p));l=ls[d['layout']];w,h=l['width'],l['height'];bp=Path(l['blockdata_filepath']);a=struct.unpack('<'+'H'*(w*h),bp.read_bytes())
  events={(e['x'],e['y']) for e in d['object_events']+d['bg_events']}
  sign=d['bg_events'][-1];anchor=sign['x'],sign['y'];ball=next((e['x'],e['y']) for e in d['object_events'] if e['graphics_id']=='OBJ_EVENT_GFX_ITEM_BALL')
  def walk(p):
   x,y=p
   return 0<=x<w and 0<=y<h and not a[y*w+x]&0xc00 and a[y*w+x]&1023 not in (0xa1,0xb0,0xb1,0xb2,0xb8,0xba,0xc2)
  gates={(x,y) for y in range(h) for x in range(w) if (x in (0,w-1) or y in (0,h-1)) and walk((x,y))}
  seen=set(gates);q=collections.deque(gates)
  while q:
   for z in adj(q.popleft()):
    if z not in seen and z not in events and walk(z):seen.add(z);q.append(z)
  assert all(any(z in seen for z in adj(e)) for e in events)
  choices=[]
  for x,y in seen:
   if not (3<=x<w-3 and 3<=y<h-3):continue
   if a[y*w+x]&1023 not in (1,2,4,0x121,0x124):continue
   if min(abs(x-u)+abs(y-v) for u,v in events)<3:continue
   dist=abs(x-anchor[0])+abs(y-anchor[1])
   if dist>12 or abs(x-ball[0])+abs(y-ball[1])<5:continue
   # A conspicuous patch next to a tree, wall or coast, not in the main path.
   blocked=sum(not walk(z) for z in adj((x,y)))
   if not blocked and a[y*w+x]&1023 not in (2,4):continue
   choices.append((abs(dist-6),-blocked,abs(x-anchor[0]),x,y))
  assert choices,(n,'no appropriate landmark hiding place')
  _,_,_,x,y=min(choices)
  d['bg_events'].append(dict(type='hidden_item',x=x,y=y,elevation=3,item=item,flag=flag))
  assert any(z in seen for z in adj((x,y)))
  out[p]=(json.dumps(d,indent=2)+'\n').encode()
  print(n,item,flag,(x,y),'landmark',anchor,'distance',abs(x-anchor[0])+abs(y-anchor[1]))
 out[F]=s.encode()
 return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args();out=make()
 if args.apply:
  for p in out:assert p.read_bytes()==base(p),p
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out))
 else:print('DRY RUN PASSED',len(out))
