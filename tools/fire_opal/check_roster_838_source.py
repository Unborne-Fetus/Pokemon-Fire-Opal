"""Check exact approved current native roster before compilation."""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[2]
reg=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text());rows=reg['rows']
assert reg['count']==len(rows)==756 and reg['official_count']==82
assert len({r['candidate_id'] for r in rows})==756
assert len({r['species'] for r in rows})==756
config=(R/'include/config/general.h').read_text()
assert '#define FIRE_OPAL_FAKEMON_COUNT 756' in config and '#define FIRE_OPAL_ROSTER_COUNT 838' in config
src=(R/'src/fire_opal_roster.c').read_text()
entries=re.findall(r'\bSPECIES_([A-Z0-9_]+),',src.split('static const enum Species sFireOpalRoster[] = {',1)[1].split('};',1)[0])
assert len(entries)==len(set(entries))==838 and set(r['species'] for r in rows)<=set(entries)
assert entries[-2:]==['TRUMBEAK','TOUCANNON']
assert 'FO_CUSTOM_TAIL_FLAG_BYTES 32' in src and 'FIRE_OPAL_FAKEMON_COUNT <=' in src
for r in rows:
 d=R/'graphics/pokemon/fire_opal'/r['species'].lower()
 for k in ('front.png','back.png','anim_front.png','normal.pal','shiny.pal','icon.png','footprint.png','overworld.png'):
  assert (d/k).is_file(),(r['species'],k)
print('PASS 838 source roster entries, 756 complete native approved custom assets and 82 stock species.')
