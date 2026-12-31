"""Targeted owner-approved balance refinement after exact 104 import.
Preserve official species and all native encounter slot levels/weights.
"""
import pathlib,json,collections,re
R=pathlib.Path(__file__).resolve().parents[2]
reg=R/'tools/fire_opal/fakemon_registry.json'; d=json.loads(reg.read_text())
rows={r['rank']:r for r in d['rows']}
wp=R/'src/data/wild_encounters.json';w=json.loads(wp.read_text())
enc={e['base_label']:e for e in w['wild_encounter_groups'][0]['encounters'] if e.get('map','').startswith('MAP_FIRE_OPAL_ROUTE')}
counts=collections.Counter(s['species'] for e in enc.values() for t in e.values() if isinstance(t,dict) for s in t['mons'])
old_official={s for s in counts if not s.startswith('SPECIES_FO_')}
changes={
  302:('gFireOpalRoute206_Evening','water_mons',4,'SPECIES_HORSEA'),
  217:('gFireOpalRoute212','land_mons',11,'SPECIES_MINIOR_METEOR_RED'),
  286:('gFireOpalRoute212_Evening','land_mons',11,'SPECIES_LARVESTA'),
  151:('gFireOpalRoute201_Evening','land_mons',8,'SPECIES_SUNKERN'),
  287:('gFireOpalRoute201_Night','land_mons',8,'SPECIES_SUNKERN'),
  15: ('gFireOpalRoute203_Evening','land_mons',8,'SPECIES_BALTOY'),
  274:('gFireOpalRoute210_Day','land_mons',11,'SPECIES_NOIBAT')
}
for rank,(label,method,j,old) in changes.items():
 r=rows[rank];was=r['wild'];sp='SPECIES_'+r['species']
 prev=enc[was['table']][was['method']]['mons'][was['slot']]
 new=enc[label][method]['mons'][j]
 assert prev['species']==sp and new['species']==old and counts[old]>=3,(rank,prev,new)
 prev['species']=was['replaced_duplicate'];counts[prev['species']]+=1
 new['species']=sp;counts[old]-=1
 r['wild']={'table':label,'method':method,'slot':j,'levels':[new['min_level'],new['max_level']],'replaced_duplicate':old}
 r['route_preference']=int(re.search(r'Route(\d+)',label)[1])
assert all(counts[s]>0 for s in old_official)
# Very rare aquatic standalone final forms must not offer endgame BST during midgame.
# Keep their native coastal water habitat (only late available water is lv30-38),
# their slot 1% and the exact native level/weight envelope, but cap BST appropriately.
sp=R/'src/data/pokemon/species_info/fire_opal_fakemon.h';s=sp.read_text()
fields=['HP','Attack','Defense','Speed','SpAttack','SpDefense']
for rank,stats in [(142,[85,85,80,85,85,85]),(232,[80,85,85,80,85,85])]:
 r=rows[rank];oldstats=r['stats'];assert len(stats)==6
 a=', '.join('.base'+k+' = '+str(v) for k,v in zip(fields,oldstats))
 b=', '.join('.base'+k+' = '+str(v) for k,v in zip(fields,stats))
 block_start=s.index(f'[SPECIES_{r["species"]}] =')
 block_end=s.index('\n    },',block_start)
 block=s[block_start:block_end];assert block.count(a)==1
 s=s[:block_start]+block.replace(a,b)+s[block_end:]
 r['stats']=stats;r['bst']=sum(stats)
sp.write_text(s);wp.write_text(json.dumps(w,indent=2)+'\n');reg.write_text(json.dumps(d,indent=2)+'\n')
print("Rebalanced 7 direct root placements; 2 rare aquatic standalone BST caps.")
