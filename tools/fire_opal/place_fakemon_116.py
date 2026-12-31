"""Additional approved wild roots: preserve every prior custom placement and all
old official availability; use source-confirmed existing Surf waters on six broad
coastal/island habitats, with existing ferry and HM gates untouched."""
import json,collections,re
from pathlib import Path
def place_approved_roots(R,oldrows,rows):
 p=R/'src/data/wild_encounters.json';d=json.loads(p.read_text());g=d['wild_encounter_groups'][0];enc=g['encounters'];rates={f['type']:f['encounter_rates'] for f in g['fields']}
 existing=[e for e in enc if e.get('map','').startswith('MAP_FIRE_OPAL_ROUTE')]
 counts=collections.Counter(s['species'] for e in existing for t in e.values() if isinstance(t,dict) for s in t['mons'])
 official={s for s in counts if not s.startswith('SPECIES_FO_')}
 # User specifically confirmed the two missing original species. Existing official
 # and custom IDs remain fixed; the two new regional entries append after all custom IDs.
 official_added=[]
 for sp,label,idx,old in [
  ('SPECIES_HAWLUCHA','gFireOpalRoute211',10,'SPECIES_ROWLET'),
  ('SPECIES_MARACTUS','gFireOpalRoute205',11,'SPECIES_BALTOY'),
 ]:
  entry=next(e for e in existing if e['base_label']==label);slot=entry['land_mons']['mons'][idx]
  assert slot['species']==old and counts[old]>=3 and not counts[sp],(sp,slot)
  slot['species']=sp;counts[old]-=1;counts[sp]+=1;official.add(sp)
  official_added.append({'species':sp,'table':label,'method':'land_mons','slot':idx,'levels':[slot['min_level'],slot['max_level']],'replaced_duplicate':old})
 rr={r['rank']:r for r in rows if r['wild_root']}
 # New native water tables only on large existing encounter-water surfaces; no geometry edits.
 # Source-confirmed entry gate: badge5 Surf, badge6+Cipher to Vigia, badge8+CIPHER to Cobriza,
 # Greevil to Laurel, guardian resolution to Corona.
 water_maps={
 'BahiaDorada':('BAHIA_DORADA',(29,37)),
 'PuertoEstela':('PUERTO_ESTELA',(35,42)),
 'PuertoVigia':('PUERTO_VIGIA',(41,47)),
 'IslaCobriza':('ISLA_COBRIZA',(46,52)),
 'IslaLaurel':('ISLA_LAUREL',(48,54)),
 'IslaCorona':('ISLA_CORONA',(50,56)),
 }
 water_assignment={
  353:('BahiaDorada','Day',1),388:('BahiaDorada','Morning',1),
  399:('BahiaDorada','Evening',1),401:('IslaCobriza','Evening',4),
  448:('PuertoEstela','Morning',2),450:('PuertoEstela','Night',1),
  489:('PuertoEstela','Day',1),493:('PuertoEstela','Evening',2),
  515:('BahiaDorada','Day',2),542:('BahiaDorada','Morning',2),
  583:('PuertoVigia','Night',2),586:('PuertoVigia','Day',2),
  588:('PuertoEstela','Night',2),590:('IslaLaurel','Night',4),
  594:('PuertoVigia','Morning',1),602:('BahiaDorada','Night',1),
  604:('IslaCorona','Day',4),621:('PuertoVigia','Evening',1),
  679:('PuertoVigia','Morning',2),704:('IslaCorona','Evening',4),
 }
 aqua={rank for rank,r in rr.items() if 'WATER' in r['types'] or r['family'] in ('fire_grass_7','grass_fairy_4')}
 assert set(water_assignment)==aqua,(set(water_assignment)^aqua)
 pool=['SPECIES_MANTINE','SPECIES_MAREANIE','SPECIES_CLAUNCHER','SPECIES_WIGLETT','SPECIES_BRUXISH','SPECIES_HORSEA','SPECIES_CORSOLA','SPECIES_CARVANHA','SPECIES_FRILLISH','SPECIES_ALOMOMOLA']
 assert set(pool)<=official
 water_records=[];added=[]
 for n,(key,(mapid,levels)) in enumerate(water_maps.items()):
  for ti,time in enumerate(['Morning','Day','Evening','Night']):
   label='gFireOpal'+key+('' if time=='Morning' else '_'+time)
   slots=[{'min_level':levels[0],'max_level':levels[1],'species':pool[(n*3+ti+j)%len(pool)]} for j in range(5)]
   c=0
   for rank,(name,when,idx) in water_assignment.items():
    if (name,when)!=(key,time):continue
    r=rr[rank];assert not slots[idx]['species'].startswith('SPECIES_FO_')
    r['wild']={'table':label,'method':'water_mons','slot':idx,'levels':list(levels),'replaced_duplicate':None,'new_surf_map':mapid}
    slots[idx]['species']='SPECIES_'+r['species'];c+=1
    # No end-stage root on lower-level coast, no excessive direct late-stage chance.
    if r['stage']=='stage_2':assert levels[0]>=45 and rates['water_mons'][idx]<=1
   data={'map':'MAP_FIRE_OPAL_'+mapid,'base_label':label,'water_mons':{'encounter_rate':10,'mons':slots}}
   added.append(data);water_records.append({'label':label,'map':mapid,'time':time,'levels':list(levels),'new_roots':c})
 # All additions distinct map/time tables; insert after existing Fire Opal regional tables, not past unrelated groups.
 idx=max(i for i,e in enumerate(enc) if e in existing)+1;enc[idx:idx]=added
 # Existing terrestrial route table count/shape and old custom placements remain exactly unchanged except selected new duplicate slots.
 added_weight=collections.Counter()
 for e in existing:
  for method,t in e.items():
   if not isinstance(t,dict):continue
   added_weight[(e['base_label'],method)]=sum(rates[method][j] for j,v in enumerate(t['mons']) if v['species'].startswith('SPECIES_FO_'))
 for r in sorted([r for k,r in rr.items() if k not in aqua],key=lambda x:(-x['bst'],x['rank'])):
  target=r['route_preference'];stage={'base':0,'stage_1':1,'stage_2':2}[r['stage']]
  cand=[]
  for e in existing:
   route=int(re.search(r'Route(\d+)',e['base_label'])[1])
   t=e.get('land_mons')
   if not t:continue
   if stage==2 and min(x['min_level'] for x in t['mons'])<43:continue
   if stage==1 and route in (201,209):continue
   # Prefer nearest coherent habitat and rare slots, distribute table occupancy.
   # Avoid adding non-aquatic creatures to water.
   for j,slot in enumerate(t['mons']):
    old=slot['species'];wt=rates['land_mons'][j];key=(e['base_label'],'land_mons');used=added_weight[key]
    if old not in official or counts[old]<3 or j<3:continue
    cap=15 if route in (201,209,202) else 34 if route in (203,204,210) else 45
    if used+wt>cap:continue
    if stage==2 and wt>4:continue
    if stage==1 and wt>10:continue
    score=(0 if route==target else 8+abs(route-target)*2)+(0 if '_' in e['base_label'] else 2)+used/3+wt/3-min(counts[old],18)/10
    # Don't put deep volcanic or snowy habitat-exclusive families in incompatible early routes.
    if target==208 and route not in (208,212):score+=9
    if target==203 and route not in (203,210):score+=6
    cand.append((score,e['base_label'],j,slot,route,wt))
  assert cand,(r['rank'],r['name'],r['stage'])
  _,label,j,slot,route,wt=min(cand,key=lambda x:x[:3]);old=slot['species'];counts[old]-=1;slot['species']='SPECIES_'+r['species'];added_weight[(label,'land_mons')]+=wt
  r['wild']={'table':label,'method':'land_mons','slot':j,'levels':[slot['min_level'],slot['max_level']],'replaced_duplicate':old}
 assert all(r.get('wild') for r in rr.values()) and all(counts[s]>0 for s in official)
 # Every initial wild root remains in its prior table, exact slot.
 lookup={e['base_label']:e for e in enc}
 for r in oldrows:
  if r.get('wild'):
   a=r['wild'];assert lookup[a['table']][a['method']]['mons'][a['slot']]['species']=='SPECIES_'+r['species'],r['rank']
 p.write_text(json.dumps(d,indent=2)+'\n')
 return {'waters':water_records,'official':official_added}
