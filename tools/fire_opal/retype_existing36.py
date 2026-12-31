#!/usr/bin/env python3
"""Apply conservative art-audited existing 36 retags to exact Fire Opal roster, no graphics/ID/save edits."""
import argparse,json,re,pathlib,collections,hashlib
p=argparse.ArgumentParser()
p.add_argument('source',type=pathlib.Path)
p.add_argument('--apply',action='store_true')
a=p.parse_args()
root=a.source
registry=root/'tools/fire_opal/fakemon_registry.json'
species=root/'src/data/pokemon/species_info/fire_opal_fakemon.h'
learnsets=root/'src/data/pokemon/fire_opal_fakemon_learnsets.h'
data=json.loads(registry.read_text()); oldspecies=species.read_text(); oldlearn=learnsets.read_text()
newsp=oldspecies; newlearn=oldlearn
edits={}
def use(ids,old,new):
 for i in ids:edits['FO_%03d'%i]=(tuple(old.split('/')),tuple(new.split('/')))
use([1255,1256,1257],'PSYCHIC/ROCK','WATER/ROCK')
use([1263],'FIRE/PSYCHIC','WATER/PSYCHIC')
use([1264],'GRASS/PSYCHIC','WATER/GRASS')
use([1285,1286],'PSYCHIC/FIRE','WATER/FIRE')
use([1136,1137,1138],'FIGHTING','WATER/FIGHTING')
use([1142,1143,1147,1148,1149],'ELECTRIC','WATER/ELECTRIC')
use([1169,1170,1171,1172,1173,1174],'ROCK/ELECTRIC','WATER/ELECTRIC')
use([1183],'FAIRY','WATER/FAIRY')
use([258,259],'ROCK/BUG','WATER/ROCK')
use([704],'GRASS/FAIRY','WATER/GRASS')
use([1160,1161,1162],'GHOST','WATER/GHOST')
use([996],'WATER/BUG','WATER/GRASS')
use([1266],'BUG/PSYCHIC','BUG/FIRE')
use([1270,1271,1272],'GROUND/PSYCHIC','GROUND/FLYING')
use([1276,1277],'FAIRY/PSYCHIC','PSYCHIC/FLYING')
use([1287],'DARK/PSYCHIC','DARK/GRASS')
assert len(edits)==36
profiles={
'GRASS':'ABSORB RAZOR_LEAF MEGA_DRAIN MAGICAL_LEAF SEED_BOMB GIGA_DRAIN LEAF_STORM',
'WATER':'WATER_GUN AQUA_JET WATER_PULSE BRINE AQUA_TAIL SURF HYDRO_PUMP',
'FLYING':'GUST PECK WING_ATTACK AERIAL_ACE AIR_CUTTER AIR_SLASH BRAVE_BIRD',
'ROCK':'ROCK_THROW ROCK_TOMB SMACK_DOWN ROCK_SLIDE POWER_GEM STONE_EDGE ANCIENT_POWER',
'FAIRY':'FAIRY_WIND DISARMING_VOICE DRAINING_KISS CHARM PLAY_ROUGH DAZZLING_GLEAM MOONBLAST',
'FIRE':'EMBER FIRE_FANG FLAME_CHARGE FIRE_SPIN LAVA_PLUME FLAMETHROWER FIRE_BLAST',
'BUG':'STRUGGLE_BUG BUG_BITE FURY_CUTTER SIGNAL_BEAM X_SCISSOR BUG_BUZZ LUNGE',
'PSYCHIC':'CONFUSION PSYBEAM CONFUSE_RAY PSYSHOCK ZEN_HEADBUTT PSYCHIC FUTURE_SIGHT'}
profiles={k:v.split() for k,v in profiles.items()}
abilities={'GRASS':'OVERGROW','GROUND':'SAND_VEIL','WATER':'WATER_VEIL','FLYING':'KEEN_EYE','ROCK':'ROCK_HEAD','FAIRY':'CUTE_CHARM','FIRE':'FLAME_BODY','GHOST':'CURSED_BODY','BUG':'SWARM','DARK':'INNER_FOCUS','PSYCHIC':'SYNCHRONIZE','ELECTRIC':'STATIC','FIGHTING':'GUTS'}
rows={r['species']:r for r in data['rows']}
assert len(rows)==len(data['rows']) and set(edits)<=set(rows) and data['count']==len(rows) and len(rows)>=550
move_defs=(root/'include/constants/moves.h').read_text()
abil_defs=(root/'include/constants/abilities.h').read_text()
def exists(m):return bool(re.search(r'\bMOVE_'+m+r'\b',move_defs))
def replace_unique(hay,old,new):
 assert hay.count(old)==1,(old[:80],hay.count(old));return hay.replace(old,new)
delta=collections.Counter(); result=[]
for sym,(old,new) in edits.items():
 row=rows[sym];assert tuple(row['types'])==old,(sym,row['types'],old)
 suffix=sym[3:]
 block=re.search(r'\[SPECIES_'+sym+r'\] = \{.*?\n    \},',newsp,re.S)
 assert block,sym
 body=block.group()
 def native(ts): return 'MON_TYPES('+', '.join('TYPE_'+x for x in ts)+')'
 body=replace_unique(body,'.types = '+native(old),'.types = '+native(new))
 lost=set(old)-set(new); gain=set(new)-set(old); assert len(gain)==1 and len(lost)<=1
 g=next(iter(gain))
 # Preserve ability-slot identity for retained type, update only removed lane;
 # for old monotypes give slot 1 new type ability, leaving the old primary slot unchanged.
 abmatch=re.search(r'(\.abilities = \{ )ABILITY_(\w+), ABILITY_(\w+), ABILITY_(\w+)( \})',body)
 assert abmatch,sym
 ab=list(abmatch.group(2,3,4));oldab=ab.copy()
 if lost:
  l=next(iter(lost));idx=old.index(l)
  # Only change the stock type-derived ability, never a hand-tuned custom ability.
  if ab[idx]==abilities[l]:ab[idx]=abilities[g]
 else:
  assert len(old)==1
  if ab[1]==abilities[old[0]]:ab[1]=abilities[g]
 assert all(re.search(r'\bABILITY_'+x+r'\b',abil_defs) for x in ab)
 body=replace_unique(body,abmatch.group(),abmatch.group(1)+', '.join('ABILITY_'+x for x in ab)+abmatch.group(5))
 newsp=replace_unique(newsp,block.group(),body)
 # Compare real native learnset with registry, then substitute removed type track at
 # comparable levels. Retain every unrelated move and all existing TM/tutor compatibility.
 lpat=r'(static const struct LevelUpMove sFireOpal'+suffix+r'LevelUpLearnset\[\] = \{\n)(.*?)(    LEVEL_UP_END\n\};)'
 lm=re.search(lpat,newlearn,re.S);assert lm,sym
 before=[[int(n),m] for n,m in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+), MOVE_(\w+)\)',lm.group(2))]
 assert before==row['moves'],(sym,before,row['moves'])
 if lost:
  l=next(iter(lost));track=dict(zip(profiles[l],profiles[g]))
  after=[[n,track.get(m,m)] for n,m in before]
  assert sum(m in track for n,m in before)>=5,sym
 else:
  after=before + [[n,m] for n,m in zip([5,12,18,24,32,40,48],profiles[g])];after.sort(key=lambda x:x[0])
 assert len({tuple(x) for x in after})==len(after) and all(exists(m) for n,m in after)
 assert len(set(m for n,m in after)&set(profiles[g]))>=5
 lbody=''.join(f'    LEVEL_UP_MOVE({n:2}, MOVE_{m}),\n' for n,m in after)
 newlearn=replace_unique(newlearn,lm.group(),lm.group(1)+lbody+lm.group(3))
 tm=re.search(r'(static const u16 sFireOpal'+suffix+r'TeachableLearnset\[\] = \{)(.*?)(\};)',newlearn);assert tm,sym
 beforetm=tm.group(2).split(',');assert beforetm[-1]=='MOVE_UNAVAILABLE'
 aftertm=sorted(set(beforetm[:-1])|{'MOVE_'+m for n,m in after})+['MOVE_UNAVAILABLE']
 newlearn=replace_unique(newlearn,tm.group(),tm.group(1)+','.join(aftertm)+tm.group(3))
 row['types']=list(new);row['moves']=after
 delta.subtract(set(old));delta.update(set(new))
 result.append(dict(species=sym,native_species_id=row.get('native_species_id'),old_types=old,new_types=new,old_abilities=oldab,new_abilities=ab,old_moves=before,new_moves=after))
assert {k:v for k,v in delta.items() if v}=={'BUG':-3,'FAIRY':-3,'FLYING':5,'GRASS':2,'PSYCHIC':-11,'ROCK':-6,'WATER':28}
# Registry matches native's original formatting. All 514+ nonaffected rows remain unchanged.
newreg=json.dumps(data,indent=2)+'\n'
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
audit={'changed':len(result),'type_delta':dict(delta),'details':result,'before_sha256':{str(x.relative_to(root)):digest(x.read_text()) for x in [registry,species,learnsets]},'after_sha256':{str(registry.relative_to(root)):digest(newreg),str(species.relative_to(root)):digest(newsp),str(learnsets.relative_to(root)):digest(newlearn)}}
if a.apply:
 for target,value in [(registry,newreg),(species,newsp),(learnsets,newlearn)]:target.write_text(value)
print(json.dumps(audit,indent=2))
