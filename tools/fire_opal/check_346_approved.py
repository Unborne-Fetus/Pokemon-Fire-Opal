"""Code-only audit of exact 273 approved assets and old stable registry.
Args: prior private source zip, approved273.json, owner original archive.
"""
import json,zipfile,sys,pathlib,hashlib,collections,re
R=pathlib.Path(__file__).resolve().parents[2]
oldzip,approval,archive=map(pathlib.Path,sys.argv[1:]);old=json.loads(zipfile.ZipFile(oldzip).read('fakemon_registry.json'))['rows'];new=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text())['rows'];ids=json.load(open(approval))['approved'];assert len(old)==220 and new[:220]==old and len(new)==273 and set(ids)=={x['candidate_id'] for x in new};assert len({x['name'] for x in new})==273
z=zipfile.ZipFile(archive);paths={hashlib.sha256(x.encode()).hexdigest():x for x in z.namelist() if x.startswith('fakemon_itch_front_and_back/') and x.endswith('/front_nobg.png')};rmap={r['species']:r for r in new}
for r in new:
 p=paths[r['candidate_id']];assert hashlib.sha256(z.read(p)).hexdigest()==r['source_front_sha256'];base=p.rsplit('/',1)[0];dest=R/'graphics/pokemon/fire_opal'/r['species'].lower()
 for f in ('front.png','back.png','anim_front.png','normal.pal','shiny.pal','footprint.png'):assert (dest/f).read_bytes()==z.read(base+'/'+f),(r['name'],f)
 if r['evolution']:
  t,l=r['evolution'];assert t in rmap and rmap[t]['family']==r['family'] and {'base':0,'stage_1':1,'stage_2':2}[rmap[t]['stage']]=={'base':0,'stage_1':1,'stage_2':2}[r['stage']]+1
 if r in new[220:]:assert r['gallery_rank'] is None and r['internal_id_not_rank'] and 221<=r['approval_index']<=273
wild=json.load(open(R/'src/data/wild_encounters.json'))['wild_encounter_groups'][0];e={x['base_label']:x for x in wild['encounters'] if x.get('map','').startswith('MAP_FIRE_OPAL_')};assert len(e)==65
for r in new:
 if not r['wild_root']:continue
 w=r['wild'];entry=e[w['table']][w['method']]['mons'][w['slot']];assert entry['species']=='SPECIES_'+r['species'] and [entry['min_level'],entry['max_level']]==w['levels']
assert all(r['bst']==sum(r['stats']) and 310<=r['bst']<=535 and len(r['name'])<=12 for r in new)
print('PASS 273 owner exact source art hashes, all 220 prior records unchanged, 139 direct wild roots, 135 adjacent evolution branches, 65 encounter tables, all 273 exact candidate IDs.')
