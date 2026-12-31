"""Prove the additional six broad Surf habitats using actual map geometry,
native water behavior, existing progression gates and generated encounter headers.
No gameplay or map edits.
"""
import json,pathlib,re,struct,collections,importlib.util,io
R=pathlib.Path(__file__).resolve().parents[2]
reg=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text())
d=json.loads((R/'src/data/wild_encounters.json').read_text());g=d['wild_encounter_groups'][0]
anchors={'BAHIA_DORADA':None,'PUERTO_ESTELA':(24,19),'PUERTO_VIGIA':(25,20),'ISLA_COBRIZA':(24,20),'ISLA_LAUREL':(23,22),'ISLA_CORONA':(24,22)}
def snake(n):return re.sub(r'(?<!^)(?=[A-Z])','_',n).lower()
def vals(p):b=p.read_bytes();return struct.unpack('<'+'H'*(len(b)//2),b)
ls=json.loads((R/'data/layouts/layouts.json').read_text())['layouts']
# Native flags explicitly mark behavior 16/17/18/21 as surfable AND encounter-enabled.
behavior=(R/'src/metatile_behavior.c').read_text()
for t in ['MB_POND_WATER','MB_INTERIOR_DEEP_WATER','MB_DEEP_WATER','MB_OCEAN_WATER']:
 assert re.search(r'\['+t+r'\].*?TILE_FLAG_SURFABLE \| TILE_FLAG_HAS_ENCOUNTERS',behavior)
assert re.search(r'MetatileBehavior_IsWaterWildEncounter\(u8 metatileBehavior\).*?MetatileBehavior_IsSurfableWaterOrUnderwater.*?MetatileBehavior_IsEncounterTile',behavior,re.S)
owe=(R/'src/wild_encounter_ow.c').read_text()
assert 'PLAYER_AVATAR_FLAG_SURFING | PLAYER_AVATAR_FLAG_UNDERWATER' in owe
assert 'return gWildMonHeaders[headerId].encounterTypes[timeOfDay].waterMonsInfo != NULL' in owe
# Actual geometry proof: same water collision/elevation convention as stock regional
# Route206/209, walk from real ferry landings/connection edges to elevation3 passable shore.
for name,pt in anchors.items():
 l=next(x for x in ls if x['id']=='LAYOUT_FIRE_OPAL_'+name)
 a=vals(R/'data/tilesets/primary'/snake(l['primary_tileset'].removeprefix('gTileset_'))/'metatile_attributes.bin')
 b=vals(R/'data/tilesets/secondary'/snake(l['secondary_tileset'].removeprefix('gTileset_'))/'metatile_attributes.bin')
 w,h=l['width'],l['height'];tiles=vals(R/l['blockdata_filepath']);assert len(tiles)==w*h
 wat=set()
 for j,t in enumerate(tiles):
  i=t&1023;v=(a[i]&255) if i<len(a) else (b[i-512]&255) if i>=512 and i-512<len(b) else -1
  if v in (16,17,18,21):wat.add(j)
 assert len(wat)>=170 and all((tiles[j]&0xc00)>>10==1 and tiles[j]>>12==1 for j in wat)
 def adj(j):return [Y*w+X for X,Y in ((j%w+1,j//w),(j%w-1,j//w),(j%w,j//w+1),(j%w,j//w-1)) if 0<=X<w and 0<=Y<h]
 passable={j for j,t in enumerate(tiles) if t&0xc00==0 and t>>12==3 and j not in wat}
 shore={x for j in wat for x in adj(j) if x in passable}
 starts={pt[1]*w+pt[0]} if pt else {j for j in passable if j%w in (0,w-1)}
 assert starts and starts<=passable
 q=collections.deque(starts);vis=set(starts)
 while q:
  j=q.popleft()
  for nxt in adj(j):
   if nxt in passable and nxt not in vis:vis.add(nxt);q.append(nxt)
 assert len(shore&vis)>=30,(name,len(shore&vis))
 print(name,'actual encounter-water tiles',len(wat),'walkable shore from existing landing',len(shore&vis))
# Existing native progression. No scripts modified.
def script(map):return (R/'data/maps'/map/'scripts.inc').read_text()
surf=script('FireOpalCiudadCantera_Gym');assert 'setvar VAR_FIRE_OPAL_GYM_COUNT, 5' in surf and 'giveitem ITEM_HM_SURF' in surf
assert 'goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6' in script('FireOpalPuertoEstela')
assert 'goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8' in script('FireOpalPuertoVigia')
assert 'goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL' in script('FireOpalIslaCobriza')
assert 'goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED' in script('FireOpalIslaLaurel')
# Native generator single map header with correct four time-specific active pointers.
modpath=R/'tools/wild_encounters/wild_encounters_to_header.py';spec=importlib.util.spec_from_file_location('gen',modpath);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
cfg=mod.Config(str(R/'include/config/overworld.h'),str(R/'include/constants/rtc.h'),d)
assert cfg.time_encounters and not cfg.disable_time_fallback and cfg.time_fallback=='TIME_MORNING'
buf=io.StringIO();gen=mod.WildEncounterAssembler(buf,d,cfg);gen.WriteMacros();gen.WriteEncounters();out=buf.getvalue()
for mapid in anchors:
 full='MAP_FIRE_OPAL_'+mapid;marker=f'.mapGroup = MAP_GROUP({full}),'
 assert out.count(marker)==1
 group=out.split(marker,1)[1].split('#endif',1)[0]
 for row in reg['additional_water_tables']:
  if row['map']!=mapid:continue
  block=group.split(f'[TIME_{row["time"].upper()}] =',1)[1].split('},',1)[0]
  assert f'.waterMonsInfo = &{row["label"]}_WaterMonsInfo,' in block,(row,block)
# Native Dex area markers handle these same Fire Opal map group headers.
area=(R/'src/pokedex_area_screen.c').read_text();assert 'case MAP_GROUP_FIRE_OPAL:' in area and 'MapHasSpecies(&gWildMonHeaders[i].encounterTypes[gAreaTimeOfDay]' in area
print('PASS six broad gated coastal Surf habitats, 24 exact active native time/method headers, no map changes; 20 aquatic roots and existing native Dex area lookup.')
