"""Add route-specific optional battles and landmark signs, preserving existing progression."""
from pathlib import Path
import json,struct,re,collections,subprocess,tempfile,shutil,argparse
# Anchor for optional battle and landmark; trainer metadata uses native existing classes.
D={
201:('LUNA','Picnicker','PICNICKER','Female','Girl',[('SANDSHREW',5),('NUMEL',6)],(7,36),(21,18),'Cactus Bend','The shaded bend shelters','Pokemon from the midday sun.','I camp beside the canyon.','Care for a friendly match?'),
202:('MILO','Youngster','YOUNGSTER','Male','Male',[('BUNNELBY',10),('SKIDDO',11)],(32,5),(24,23),'Orchard Lane','The fields supply Espiga','with food and berries.','My partners help on the farm.','They have plenty of energy!'),
203:('NORA','Picnicker','PICNICKER','Female','Girl',[('SNORUNT',17),('ROCKRUFF',18)],(28,30),(6,44),'Nival Overlook','The sheltered trail offers','a view of the highlands.','We came to see the peaks.','How about a warm-up battle?'),
204:('TEO','Bug Catcher','BUG_CATCHER','Male','Male',[('VIVILLON',22),('CHARJABUG',23)],(24,12),(7,39),'Mistwood Clearing','Wildflowers grow here','beneath the forest canopy.','I watch the forest insects.','Let me show you my partners!'),
205:('IRIS','Hiker','HIKER','Male','Hiker',[('NOSEPASS',28),('LYCANROC',30)],(16,23),(44,8),'Cantera Ridge','The ridge overlooks the','road down to Bahia Dorada.','We train on rocky trails.','Can you keep your footing?'),
206:('MAR','Fisherman','FISHERMAN','Male','Hiker',[('CORPHISH',34),('WUGTRIO',35)],(18,21),(48,23),'Golden Dunes','The grass behind the beach','helps hold the dunes in place.','The sea is calm today.','Time for a battle on land!'),
207:('ABEL','Bug Catcher','BUG_CATCHER','Male','Male',[('HERACROSS',37),('LOKIX',39)],(26,14),(8,44),'Windwood Grove','Travelers rest here before','continuing to Puerto Estela.','My partners love the woods.','Can you match their speed?'),
208:('LIA','Lass','LASS','Female','Female',[('SALANDIT',44),('DUGTRIO',45)],(14,35),(8,9),'Obsidian Pass','Dark stones along the trail','hint at the volcanic past.','I collect unusual stones.','My team likes this terrain!'),
209:('INESA','Picnicker','PICNICKER','Female','Girl',[('WINGULL',5),('AZURILL',6)],(24,22),(10,8),'Candela Cove','A sheltered beach lies','beyond the dunes.','I came to watch the waves.','Would you like to battle?'),
210:('IVO','Hiker','HIKER','Male','Hiker',[('SNOVER',19),('CUBCHOO',20)],(26,15),(16,8),'Highland Lookout','This quiet path ends here.','Sierra Nival lies south.','The air is cooler up here.','My team is used to it!'),
211:('ROSA','Picnicker','PICNICKER','Female','Girl',[('BRELOOM',38),('LEAVANNY',39)],(33,6),(41,10),'Estela Woodland','The old woodland trail','ends in a secluded clearing.','I look for unusual plants.','My team can teach you a lot!'),
212:('HUGO','Ruin Maniac','MANIAC','Male','Hiker',[('MAGCARGO',46),('COALOSSAL',48)],(27,13),(17,7),'Cinder Lookout','The foothill trail ends here.','Obsidia lies to the south.','Volcanic stones fascinate me.','My team has adapted to them!'),
}
# Use a gender-compatible native Hiker portrait for Route 205.
D[205]=('IVAN',)+D[205][1:]
R=Path('.'); L=R/'data/layouts'; M=R/'data/maps'
ls={x['id']:x for x in json.loads((L/'layouts.json').read_bytes())['layouts']}
def near(p):x,y=p;return [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
def writeplan():
 out={};defs=[];parties=[]
 opp=Path('include/constants/opponents.h');party=Path('src/data/trainers.party')
 header=opp.read_text(encoding='utf-8');ps=party.read_text(encoding='utf-8')
 assert '#define TRAINERS_COUNT_EMERALD     890' in header
 species=Path('include/constants/species.h').read_text(encoding='utf-8')
 gfx=Path('include/constants/event_objects.h').read_text(encoding='utf-8')
 for n,entry in D.items():
  name,cls,g,gndr,music,mons,anchor,landmark,title,desc1,desc2,intro1,intro2=entry
  base=f'FireOpalRoute{n}';ident=f'TRAINER_FIRE_OPAL_ROUTE{n}_EXPLORER'
  assert ident not in header and ident not in ps
  assert 'OBJ_EVENT_GFX_'+g in gfx
  p=M/base/'map.json';s=M/base/'scripts.inc';d=json.loads(p.read_bytes());l=ls[d['layout']];w,h=l['width'],l['height'];bp=R/l['blockdata_filepath'];a=list(struct.unpack('<'+'H'*(w*h),bp.read_bytes()))
  assert len(d['object_events'])==3 and len(d['bg_events'])==1
  occupied={(o['x'],o['y']) for o in d['object_events']+d['bg_events']}
  def walk(p):x,y=p;return 0<=x<w and 0<=y<h and not(a[y*w+x]&0xc00)
  gates={(x,y) for y in range(h) for x in range(w) if (x in (0,w-1) or y in (0,h-1)) and walk((x,y))}
  def reach(blocked):
   q=collections.deque([min(gates)]);seen=set(q)
   while q:
    for z in near(q.popleft()):
     if z not in seen and z not in blocked and walk(z):seen.add(z);q.append(z)
   return seen
  def pick(anchor):
   candidates=[(x,y) for y in range(3,h-3) for x in range(3,w-3) if walk((x,y)) and (a[y*w+x]&1023) not in (0xd,0x15) and (x,y) not in occupied and all(abs(x-u)+abs(y-v)>=3 for u,v in occupied)]
   for p in sorted(candidates,key=lambda p:((p[0]-anchor[0])**2+(p[1]-anchor[1])**2,p)):
    trial=occupied|{p};seen=reach(trial)
    if gates<=seen and all(any(q in seen for q in near(o)) for o in trial):
     occupied.add(p);return p,seen
   raise ValueError((base,anchor))
  pos,seen=pick(anchor)
  face=next(f for f,q in zip(('RIGHT','LEFT','DOWN','UP'),near(pos)) if q in seen)
  d['object_events'].append(dict(graphics_id='OBJ_EVENT_GFX_'+g,x=pos[0],y=pos[1],elevation=3,movement_type='MOVEMENT_TYPE_FACE_'+face,movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NORMAL',trainer_sight_or_berry_tree_id='0',script=base+'_Explorer',flag='0'))
  lp,_=pick(landmark)
  d['bg_events'].append(dict(type='sign',x=lp[0],y=lp[1],elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=base+'_Landmark'))
  a[lp[1]*w+lp[0]]=0x3403
  assert gates<=reach(occupied)
  out[bp]=struct.pack('<'+'H'*(w*h),*a);out[p]=(json.dumps(d,indent=2)+'\n').encode()
  lines=[intro1,intro2,'That was a great match!',title,desc1,desc2]
  assert all(len(t)<=32 for t in lines),(n,[(t,len(t)) for t in lines])
  ss=s.read_text(encoding='utf-8').rstrip()
  ss+=f'\n\n{base}_Explorer::\n\ttrainerbattle_single {ident}, {base}_Explorer_Intro, {base}_Explorer_Defeat\n\tmsgbox {base}_Explorer_After, MSGBOX_AUTOCLOSE\n\tend\n\n{base}_Explorer_Intro:\n\t.string "{intro1}\\n{intro2}$"\n\n{base}_Explorer_Defeat:\n\t.string "That was a great match!$"\n\n{base}_Explorer_After:\n\t.string "Enjoy the rest of the trail!$"\n\n{base}_Landmark::\n\tmsgbox {base}_Landmark_Text, MSGBOX_SIGN\n\tend\n\n{base}_Landmark_Text:\n\t.string "{title}\\n{desc1}\\l{desc2}$"\n'
  out[s]=ss.encode()
  defs.append(f'#define {ident} {890+n-201}')
  block=f'=== {ident} ===\nName: {name}\nClass: {cls}\nPic: {cls}\nGender: {gndr}\nMusic: {music}\nDouble Battle: No\nAI: Basic Trainer\n'
  for mon,lv in mons:
   assert re.search(r'\bSPECIES_'+mon+r'\b',species),mon
   block+=f'\nSPECIES_{mon}\nLevel: {lv}\nIVs: 8 HP / 8 Atk / 8 Def / 8 SpA / 8 SpD / 8 Spe\n'
  parties.append(block)
  print(base,title,'trainer',name,pos,'landmark',lp)
 out[opp]=header.replace('#define TRAINERS_COUNT_EMERALD     890','\n'.join(defs)+'\n\n#define TRAINERS_COUNT_EMERALD     902').encode()
 out[party]=(ps.rstrip()+'\n\n\n'+'\n\n'.join(parties)).rstrip().encode()+b'\n'
 return out
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
 out=writeplan()
 if args.apply:
  backup=Path(tempfile.mkdtemp(prefix='fire-opal-route-content-'))
  for p in out:
   q=backup/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  for p,b in out.items():p.write_bytes(b)
  print('APPLIED',len(out),'files; backup',backup)
 else:print('DRY RUN PASSED',len(out),'files')
