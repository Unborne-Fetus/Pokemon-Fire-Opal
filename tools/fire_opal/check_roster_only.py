"""Static exact regional roster and unchanged encounter/party structure checks."""
import json, re, hashlib, struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
# Preserve the baseline audit for the 71-species source; after approved additions,
# use the expanded exact-roster and save-extension regression.
if "#define FIRE_OPAL_ROSTER_COUNT 293" in (ROOT/"include/config/general.h").read_text():
    import runpy
    runpy.run_path(str(ROOT/"tools/fire_opal/check_fakemon_220.py"), run_name="__main__")
    raise SystemExit(0)
if "#define FIRE_OPAL_ROSTER_COUNT 175" in (ROOT/"include/config/general.h").read_text():
    import runpy
    runpy.run_path(str(ROOT/"tools/fire_opal/check_fakemon_104.py"), run_name="__main__")
    raise SystemExit(0)
def read(p):return (ROOT/p).read_text()
def sha(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
d=json.loads(read('tools/fire_opal/strict_roster.json'))
A=set(d['approved_species']);assert len(A)==71
forms=set(x for xs in d['equivalent_forms'].values() for x in xs)
allowed=A|forms
data=json.loads(read('src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
region=[e for e in data if e.get('map','').startswith('MAP_FIRE_OPAL_ROUTE')]
shape=lambda e:{k:({**v,'mons':[{a:b for a,b in r.items() if a!='species'} for r in v['mons']]} if isinstance(v,dict) else v) for k,v in e.items()}
assert d['wild_shapes']=={e['base_label']:sha(shape(e)) for e in region}
assert d['legacy_wild_hash']==sha([e for e in data if e not in region])
wild={r['species'].removeprefix('SPECIES_') for e in region for t in e.values() if isinstance(t,dict) for r in t['mons']}
assert wild<=A
assert wild|{'MAUSHOLD_THREE'}|set(d['postgame_events'])==A,(A-wild)
parts=re.split(r'(?m)(^=== .*? ===\n)',read('src/data/trainers.party'))
teams={}
for i in range(1,len(parts),2):
 if 'TRAINER_FIRE_OPAL_' not in parts[i]:continue
 name=re.search(r'TRAINER_FIRE_OPAL_(\w+)',parts[i])[1];body=parts[i+1]
 assert sha(re.sub(r'(?m)^SPECIES_\w+$','SPECIES_ROSTER_SLOT',body))==d['trainer_non_species_hashes'][name]
 team=re.findall(r'(?m)^SPECIES_(\w+)\nLevel: \d+',body);assert team and set(team)<=A
 teams[name]=team
assert teams==d['teams']
s=read('src/fire_opal_roster.c')
arr=re.search(r'sFireOpalRoster\[\] = \{(.*?)\};',s,re.S)[1]
entries=re.findall(r'SPECIES_(\w+)',arr)
assert len(entries)==len(set(entries))==71 and set(entries)==A
assert all('SPECIES_'+f in s for f in forms)
assert '#define FIRE_OPAL_ROSTER_COUNT 71' in read('include/config/general.h')
assert 'SPECIES_FUECOCO' in read('src/starter_choose.c') and 'SPECIES_TREECKO' in read('src/starter_choose.c') and 'SPECIES_MUDKIP' in read('src/starter_choose.c')
assert 'MAP_FIRE_OPAL_PUEBLO_CANDELA), WARP_ID_NONE, 20, 17' in read('src/new_game.c')
assert 'SetMainCallback2(CB2_ReturnToFieldContinueScriptPlayMapMusic)' in read('src/battle_setup.c')
assert 'FireOpalRosterIndexFromNational(nationalDexNo)' in read('src/pokedex.c')
assert 'pokemonListCount = FIRE_OPAL_ROSTER_COUNT;' in read('src/pokedex.c')
assert read('src/pokedex.c').count('== FIRE_OPAL_ROSTER_COUNT')==2
assert read('src/pokemon.c').count('if (!FireOpalRosterContains(evolutions[i].targetSpecies))')==7
assert 'EVO_LEVEL_BATTLE_ONLY, 25, SPECIES_MAUSHOLD_FOUR' in read('src/data/pokemon/species_info/gen_9_families.h')
assert 'EVO_LEVEL_BATTLE_ONLY, 25, SPECIES_MAUSHOLD_THREE' in read('src/data/pokemon/species_info/gen_9_families.h')
for function in ['IsNationalPokedexEnabled','IsMysteryEventEnabled','IsMysteryGiftEnabled']:
 assert re.search(r'bool32 '+function+r'\(void\)\s*\{\s*#if FIRE_OPAL_ROSTER_ONLY && defined\(EMERALD\)\s*return FALSE;',read('src/event_data.c'))
for mapfile in ROOT.glob('data/maps/FireOpal*/map.json'):
 m=json.loads(mapfile.read_text())
 for w in m.get('warp_events') or []:assert w['dest_map'].startswith('MAP_FIRE_OPAL_'), (mapfile,w)
 for c in m.get('connections') or []:assert c['map'].startswith('MAP_FIRE_OPAL_'),(mapfile,c)
 script=mapfile.with_name('scripts.inc').read_text()
 script=re.sub(r'#if FIRE_OPAL_ROSTER_ONLY\n(.*?)#else\n.*?#endif',r'\1',script,flags=re.S)
 for target in re.findall(r'(?m)^\s*warp (MAP_\w+)',script):assert target.startswith('MAP_FIRE_OPAL_'),(mapfile,target)
 for species in re.findall(r'\bSPECIES_(\w+)',script):assert species in allowed,(mapfile,species)
print(f'PASS: exact {len(A)} regional dex entries, {len(wild)} wild species, two mythicals, one evolution, {len(teams)} teams, {len(region)} wild tables; sealed region, save-compatible filtering and native evolution roster gates')
