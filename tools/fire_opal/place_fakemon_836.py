import collections,json,re
def place_approved_roots(R,oldrows,rows,dry=False):
 p=R/'src/data/wild_encounters.json';d=json.loads(p.read_text());g=d['wild_encounter_groups'][0];es=[e for e in g['encounters'] if e.get('map','').startswith('MAP_FIRE_OPAL_')]
 rates={f['type']:f['encounter_rates'] for f in g['fields']};c=collections.Counter(m['species'] for e in es for t in e.values() if isinstance(t,dict) for m in t['mons']);orig=c.copy();used=collections.Counter()
 for r in sorted((r for r in rows if r['wild_root']),key=lambda x:(-x['bst'],x['rank'])):
  aq='WATER' in r['types'] or r.get('water_habitat');stage=r['stage'];minlv=43 if stage=='stage_2' else 27 if stage=='stage_1' else 0;opts=[]
  for e in es:
   label=e['base_label'];route=int(re.search(r'Route(\d+)',label).group(1)) if 'Route' in label else 206;method='water_mons' if aq else 'land_mons';t=e.get(method)
   if not t:continue
   for i,x in enumerate(t['mons']):
    rate=rates[method][i];sp=x['species'];lo=x['min_level'];hi=x['max_level']
    if sp.startswith('SPECIES_FO_') or sp in ('SPECIES_GASTLY','SPECIES_PIKIPEK') or c[sp]<=1:continue
    # Keep the highest-tier evolved creatures to rare late tables where capacity permits.
    penalty=max(0,minlv-lo)
    score=(penalty,rate>10,rate>5,abs(route-r['route_preference'])*10 if not aq else abs(lo-(45 if stage=='stage_2' else 35 if stage=='stage_1' else 29)),used[label],abs(rate-(1 if stage=='stage_2' else 4)),label,i)
    opts.append((score,e,method,i,x))
  assert opts,(r['name'],r['types'],r['stage']);_,e,method,i,x=min(opts,key=lambda a:a[0]);sp=x['species'];r['wild']={'table':e['base_label'],'method':method,'slot':i,'levels':[x['min_level'],x['max_level']],'replaced_duplicate':sp};x['species']='SPECIES_'+r['species'];c[sp]-=1;c[x['species']]+=1;used[e['base_label']]+=1
 assert all(c[k]>=1 for k in orig) and all(c[k]==v for k,v in orig.items() if k.startswith('SPECIES_FO_')) and all(c['SPECIES_'+r['species']]==1 for r in rows if r['wild_root'])
 if not dry:p.write_text(json.dumps(d,indent=2)+'\n')
 return {'new_root_count':sum(r['wild_root'] for r in rows)}
