from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[2]
regpath=R/'tools/fire_opal/fakemon_registry.json';reg=json.loads(regpath.read_text());assert reg['count']==756 and reg['official_count']==80
last=reg['rows'][-1]['species'];assert last=='FO_1496'
def edit(rel,a,b):
 p=R/rel;s=p.read_text();assert s.count(a)==1,(rel,a,s.count(a));p.write_text(s.replace(a,b))
species=['TRUMBEAK','TOUCANNON']
sc=(R/'include/constants/species.h').read_text()
for k,i in zip(species,(732,733)):assert re.search(r'(?m)^\s*SPECIES_'+k+r'\s*=\s*'+str(i)+r',',sc)
assert not any(r.get('native_species_id') in (732,733) for r in reg['rows'])
w=json.loads((R/'src/data/wild_encounters.json').read_text())
existing=[(e['base_label'],key,i) for e in w['wild_encounter_groups'][0]['encounters'] if e.get('map','').startswith('MAP_FIRE_OPAL_') for key,t in e.items() if isinstance(t,dict) for i,m in enumerate(t['mons']) if m['species']=='SPECIES_PIKIPEK'];assert existing
f=(R/'src/data/pokemon/species_info/gen_7_families.h').read_text()
assert 'EVOLUTION({EVO_LEVEL, 14, SPECIES_TRUMBEAK})' in f and 'EVOLUTION({EVO_LEVEL, 28, SPECIES_TOUCANNON})' in f
s='src/fire_opal_roster.c';h='src/data/pokemon/fire_opal_roster_index.h'
edit(s,'    SPECIES_'+last+',\n};','    SPECIES_'+last+',\n    SPECIES_TRUMBEAK,\n    SPECIES_TOUCANNON,\n};')
edit(h,'    [SPECIES_'+last+'] = 836,','    [SPECIES_'+last+'] = 836,\n    [SPECIES_TRUMBEAK] = 837,\n    [SPECIES_TOUCANNON] = 838,')
edit(h,'    [NATIONAL_DEX_'+last+'] = 836,','    [NATIONAL_DEX_'+last+'] = 836,\n    [NATIONAL_DEX_TRUMBEAK] = 837,\n    [NATIONAL_DEX_TOUCANNON] = 838,')
edit(h,'    NATIONAL_DEX_'+last+',\n};','    NATIONAL_DEX_'+last+',\n    NATIONAL_DEX_TRUMBEAK,\n    NATIONAL_DEX_TOUCANNON,\n};')
edit('include/config/general.h','#define FIRE_OPAL_ROSTER_COUNT 836','#define FIRE_OPAL_ROSTER_COUNT 838')
reg['official_count']=82;reg['additional_official_species']+=['TRUMBEAK','TOUCANNON'];reg['approved_toucannon_line']=dict(base='PIKIPEK',levels=[14,28],evolutions=species,nativeIDs=[732,733],preserved_base_encounters=existing)
regpath.write_text(json.dumps(reg,indent=2)+'\n')
print('APPEND exactly 2 owner-approved stock species; Pikipek native Lv14 -> Trumbeak, Lv28 -> Toucannon; preserved',len(existing),'Pikipek encounters.')
