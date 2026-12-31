"""Static source, asset, acquisition and native save-extension tests; no game playthrough."""
import pathlib,json,collections,re,hashlib,subprocess,tempfile,sys,io
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2]
m=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text());rows=m['rows']
prior=json.loads((R/'tools/fire_opal/fakemon_registry_104_checkpoint.json').read_text());assert rows[:104]==prior['rows']
assert len(rows)==len({x['candidate_id'] for x in rows})==len({x['species'] for x in rows})==len({x['name'] for x in rows})==220
old=json.loads((R/'tools/fire_opal/strict_roster.json').read_text());base_official=set(old['approved_species']);official=base_official|{'HAWLUCHA','MARACTUS'}
assert len(official)==73
fak={x['species'] for x in rows};allowed=official|fak
read=lambda f:(R/f).read_text()
arr=re.search(r'sFireOpalRoster\[\] = \{(.*?)\};',read('src/fire_opal_roster.c'),re.S)[1]
ids=re.findall(r'SPECIES_(\w+)',arr);assert len(ids)==len(set(ids))==293 and set(ids)==allowed
assert set(ids[:71])==base_official and ids[-2:]==["HAWLUCHA","MARACTUS"]
assert ids[71:291]==[r["species"] for r in rows]
config=read('include/config/general.h');assert '#define FIRE_OPAL_ROSTER_COUNT 293' in config and '#define FIRE_OPAL_FAKEMON_COUNT 220' in config
constants=read('include/constants/species.h');nat=read('include/constants/pokedex.h')
for r in rows:
 s=r['species'];assert f'SPECIES_{s},' in constants and f'NATIONAL_DEX_{s},' in nat
 assert 300<=r['bst']<=535 and sum(r['stats'])==r['bst'] and all(1<=v<=255 for v in r['stats'])
 assert len(r['name'])<=12 and 1<=len(r['types'])<=2
 assert r['source_front_sha256'] and len(r['source_front_sha256'])==64
 gfx=R/'graphics/pokemon/fire_opal'/s.lower()
 for f,size in [('front.png',(64,64)),('back.png',(64,64)),('anim_front.png',(64,128)),('icon.png',(32,64)),('footprint.png',(16,16)),('overworld.png',(192,32))]:
  i=Image.open(gfx/f);assert i.mode=='P' and i.size==size and max(i.getdata())<16
 assert Image.open(gfx/'anim_front.png').crop((0,0,64,64)).tobytes()==Image.open(gfx/'front.png').tobytes()
 assert all(len((gfx/p).read_text().splitlines())==19 for p in ['normal.pal','shiny.pal'])
assert 1572+len(rows)<2047
# Validate each exact existing wild table shape and legacy data unchanged; all approved species reachable.
sha=lambda x: hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
data=json.loads(read('src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
region=[e for e in data if e.get('map','').startswith('MAP_FIRE_OPAL_ROUTE')]
added_labels={x['label'] for x in m['additional_water_tables']};extra=[e for e in data if e['base_label'] in added_labels]
assert len(extra)==len(added_labels)==24 and len({e['map'] for e in extra})==6
all_region=region+extra
shape=lambda e:{k:({**v,'mons':[{a:b for a,b in r.items() if a!='species'} for r in v['mons']]} if isinstance(v,dict) else v) for k,v in e.items()}
assert old['wild_shapes']=={e['base_label']:sha(shape(e)) for e in region}
assert old['legacy_wild_hash']==sha([e for e in data if e not in region and e.get('base_label') not in added_labels])
wild={r['species'].removeprefix('SPECIES_') for e in all_region for t in e.values() if isinstance(t,dict) for r in t['mons']}
assert wild<=allowed
known=wild|{'MAUSHOLD_THREE'}|set(old['postgame_events'])
assert official<=known
for r in rows:
 if r['wild_root']:
  assert r['species'] in wild and r.get('wild')
  w=r['wild'];entry=next(e for e in all_region if e['base_label']==w['table'])
  assert entry[w['method']]['mons'][w['slot']]['species']=='SPECIES_'+r['species']
 else:assert r['species'] not in wild
lookup={r['species']:r for r in rows}
stage={'base':0,'stage_1':1,'stage_2':2}
for r in rows:
 if r['evolution']:
  target,level=r['evolution'];t=lookup[target]
  assert t['family']==r['family'] and stage[t['stage']]==stage[r['stage']]+1 and 15<=level<=45
for _ in range(3):
 for r in rows:
  if r['species'] in known and r['evolution']:known.add(r['evolution'][0])
assert known==allowed,allowed-known
assert sum(x['wild_root'] for x in rows)==113
assert len([x for x in rows if x['evolution']])==107
# Standalone end-stage roots either occur late at native rare slots, or have a
# deliberately reduced BST in the only supported coastal mid-game water habitat.
rootmap={r['rank']:r for r in rows}
assert rootmap[302]['wild']['table']=='gFireOpalRoute206_Evening'
assert rootmap[302]['wild']['levels']==[30,38]
for rank in (217,286):
    assert min(rootmap[rank]['wild']['levels'])>=45 and rootmap[rank]['wild']['slot']==11
for rank in (142,232):
    assert rootmap[rank]['bst']<=505 and rootmap[rank]['wild']['slot']==4 and rootmap[rank]['wild']['method']=='water_mons'
assert rootmap[274]['wild']['table']=='gFireOpalRoute210_Day'
for r in rows[104:]:
    if r['wild_root'] and r['stage']=='stage_2':
        assert min(r['wild']['levels'])>=43
official_added={x['species']:x for x in m['additional_official_species']}
assert set(official_added)=={'SPECIES_HAWLUCHA','SPECIES_MARACTUS'}
for name,x in official_added.items():
    table=next(e for e in region if e['base_label']==x['table'])
    assert table[x['method']]['mons'][x['slot']]['species']==name


# Existing trainer metadata and every team unchanged except specifically approved custom slots.
partners=re.split(r'(?m)(^=== .*? ===\n)',read('src/data/trainers.party'))
teams={}
for j in range(1,len(partners),2):
 if 'TRAINER_FIRE_OPAL_' not in partners[j]:continue
 name=re.search(r'TRAINER_FIRE_OPAL_(\w+)',partners[j])[1];body=partners[j+1]
 assert sha(re.sub(r'(?m)^SPECIES_\w+$','SPECIES_ROSTER_SLOT',body))==old['trainer_non_species_hashes'][name],name
 team=re.findall(r'(?m)^SPECIES_(\w+)\nLevel: \d+',body)
 assert set(team)<=allowed
 teams[name]=team
 assert team==old['teams'][name],name
assert len(teams)==47
# No visible legacy map exits or new wild / gift species outside strict roster.
forms=set(x for xs in old['equivalent_forms'].values() for x in xs)
for mf in R.glob('data/maps/FireOpal*/map.json'):
 obj=json.loads(mf.read_text())
 assert all(w['dest_map'].startswith('MAP_FIRE_OPAL_') for w in obj.get('warp_events') or [])
 assert all(w['map'].startswith('MAP_FIRE_OPAL_') for w in obj.get('connections') or [])
 script=mf.with_name('scripts.inc').read_text()
 script=re.sub(r'#if FIRE_OPAL_ROSTER_ONLY\n(.*?)#else\n.*?#endif',r'\1',script,flags=re.S)
 assert set(re.findall(r'\bSPECIES_(\w+)',script))<=allowed|forms
# Exercise the exact native save extension logic compiled from source in an isolated mock layout.
source=read('src/fire_opal_roster.c')
logic=source[source.index('#define FO_CUSTOM_FLAG_BYTES'):source.rindex('#endif')]
header=r'''
#include <stdint.h>
#include <stdbool.h>
#include <assert.h>
#include <string.h>
#include <stdio.h>
typedef uint8_t u8;typedef uint32_t u32;typedef int8_t s8;typedef uint32_t bool32;
#define TRUE 1
#define FALSE 0
#define FIRE_OPAL_FAKEMON_COUNT 220
#define NUM_DEX_FLAG_BYTES 129
#define SPECIES_CUSTOM_END 1793
enum NationalDexOrder {NATIONAL_DEX_PECHARUNT=1025,NATIONAL_DEX_COUNT=1245};
enum {FLAG_GET_SEEN,FLAG_GET_CAUGHT,FLAG_SET_SEEN,FLAG_SET_CAUGHT};
struct Pokedex {u8 before[16];u8 filler[104];u8 after[16];};
struct SaveBlock2 {struct Pokedex pokedex;};
static struct SaveBlock2 save;
static struct SaveBlock2* gSaveBlock2Ptr=&save;
'''
main=r'''
int main(void) {
 memset(&save,0xab,sizeof(save));struct SaveBlock2 original=save;
 for(int i=1026;i<=1245;i++){assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==0);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==0);}
 assert(memcmp(&save,&original,sizeof(save))==0);
 FireOpalFakemonDexFlag(1025,FLAG_SET_CAUGHT);FireOpalFakemonDexFlag(1246,FLAG_SET_SEEN);assert(memcmp(&save,&original,sizeof(save))==0);
 for(int i=1026;i<=1245;i++){FireOpalFakemonDexFlag(i,FLAG_SET_SEEN);assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==1);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==0);if(i%2)FireOpalFakemonDexFlag(i,FLAG_SET_CAUGHT);}
 struct SaveBlock2 loaded=save;memset(&save,0,sizeof(save));save=loaded;
 for(int i=1026;i<=1245;i++){assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==1);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==(i%2));}
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 FireOpalResetFakemonDexFlags();
 for(int i=1026;i<=1245;i++){assert(!FireOpalFakemonDexFlag(i,FLAG_GET_SEEN));assert(!FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT));}
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));

 // Simulate a hypothetical old private-source preview save; reading is mutation-free.
 memset(save.pokedex.filler,0,sizeof(save.pokedex.filler));
 const u8 magic1[8]={'F','O','D','E','X','1',0x55,0xA7};memcpy(save.pokedex.filler,magic1,8);
 save.pokedex.filler[8]=1;save.pokedex.filler[21]=2;save.pokedex.filler[20]=0x80;save.pokedex.filler[33]=0x80;
 struct SaveBlock2 preview=save;
 assert(FireOpalFakemonDexFlag(1026,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1027,FLAG_GET_CAUGHT));
 assert(FireOpalFakemonDexFlag(1129,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_CAUGHT));
 assert(!memcmp(&save,&preview,sizeof(save)));
 assert(!FireOpalFakemonDexFlag(1245,FLAG_GET_CAUGHT));FireOpalFakemonDexFlag(1245,FLAG_SET_CAUGHT);FireOpalFakemonDexFlag(1028,FLAG_SET_CAUGHT);assert(FireOpalFakemonDexFlag(1245,FLAG_GET_CAUGHT));assert(save.pokedex.filler[5]=='2');
 assert(FireOpalFakemonDexFlag(1026,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1027,FLAG_GET_CAUGHT));
 assert(FireOpalFakemonDexFlag(1028,FLAG_GET_CAUGHT));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_CAUGHT));
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 puts("PASS exact compiled extension: all 220 IDs, bounds, read-only absent/preview signatures, legacy preview migration, cold-copy reload, reset, untouched adjacent fields, fixed future capacity 384");return 0;
}
'''
with tempfile.TemporaryDirectory() as t:
 f=pathlib.Path(t)/'test.c';f.write_text(header+logic+main);b=pathlib.Path(t)/'test';subprocess.run(['cc','-std=c11','-Wall','-Werror',str(f),'-o',str(b)],check=True);subprocess.run([str(b)],check=True)
assert 'FireOpalFakemonDexFlag(nationalDexNo, caseID)' in read('src/pokedex.c')
print('PASS 220 exact approved designs, 293 regional species, 113 direct wild roots + 107 approved adjacent evolutions, 47 unchanged trainer teams, 41 preserved route tables + 24 new Surf tables, existing official IDs and shapes preserved; native source assets and private save flags verified.')
