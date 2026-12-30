#!/usr/bin/env python3
"""Structural checks for the approved Fire Opal native roster (no emulation/playtest)."""
from pathlib import Path
from collections import Counter
import hashlib
import importlib.util
import io
import json
import re
import struct

ROOT = Path(__file__).resolve().parents[2]
manifest = json.loads((ROOT / 'tools/fire_opal/approved_roster.json').read_text())
content = json.loads((ROOT / 'src/data/wild_encounters.json').read_text())
main = content['wild_encounter_groups'][0]
expected = set('ALOMOMOLA BALTOY BARBOACH BOUNSWEET BRUXISH CARBINK CARVANHA CATERPIE CHATOT CLAUNCHER CLOBBOPUS CORPHISH CORSOLA CRAMORANT CUTIEFLY DIANCIE DUCKLETT DURANT DUSKULL DWEBBLE ESPURR FLABEBE_RED FRILLISH FUECOCO GOLETT GROOKEY HEATMOR HOOTHOOT HORSEA KECLEON KRABBY LARVESTA LILLIPUP LITWICK MAGBY MANTINE MAREANIE MILTANK MINIOR_METEOR_RED MUDKIP NACLI NATU NOIBAT NYMBLE TAUROS_PALDEA_COMBAT PASSIMIAN PIKIPEK POOCHYENA PURRLOIN ROWLET SABLEYE SALANDIT SANDILE SHUPPET SILICOBRA SLUGMA SNOM SUNKERN TAROUNTULA TIRTOUGA TRAPINCH TREECKO TYMPOLE VOLCANION WIGLETT WIMPOD WOOBAT ZUBAT'.split())
assert len(expected) == 68
sha = lambda x: hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
base = {int(x['map'][-3:]): x for x in main['encounters'] if x['base_label'].startswith('gFireOpalRoute') and '_' not in x['base_label']}
assert set(base) == set(range(201, 213))
assert {str(k): sha(v) for k, v in base.items()} == manifest['existing_table_hashes']
assert sha([e for e in main['encounters'] if not e.get('map', '').startswith('MAP_FIRE_OPAL_ROUTE')]) == manifest['non_fire_opal_hash']
assert sha(content['wild_encounter_groups'][1:]) == manifest['other_groups_hash']
variants = {(int(e['map'][-3:]), e['base_label'].rsplit('_', 1)[1]): e for e in main['encounters'] if e['base_label'].startswith('gFireOpalRoute') and '_' in e['base_label']}
rows = {(x['route'], x['time'], x['area'], x['slot']): x for x in manifest['placements']}
assert len(rows) == len(manifest['placements']) == 66
assert {x['species'] for x in rows.values()} | set(manifest['mythical_events']) == expected
assert len({x['species'] for x in rows.values()}) == 66
rates = {f['type']: f['encounter_rates'] for f in main['fields']}
seen = set()
for (route, time), entry in variants.items():
    assert time in ('Day', 'Evening', 'Night') and entry['map'] == base[route]['map']
    for area, table in entry.items():
        if area in ('map', 'base_label'):
            continue
        original = base[route][area]
        assert table['encounter_rate'] == original['encounter_rate'] and len(table['mons']) == len(original['mons']) == len(rates[area])
        weight = 0
        for slot, (old, new) in enumerate(zip(original['mons'], table['mons'])):
            key = route, time, area, slot
            if key not in rows:
                assert old == new
                continue
            record = rows[key]
            assert new['species'] == 'SPECIES_' + record['species'] and old['species'] != new['species']
            assert old['min_level'] == new['min_level'] == record['min_level']
            assert old['max_level'] == new['max_level'] == record['max_level']
            assert record['weight'] == rates[area][slot]
            assert record['species'] not in manifest['mythical_events']
            seen.add(key)
            weight += record['weight']
        # New species occupy a small fraction of each table; baseline morning remains intact.
        assert weight <= (15 if route in (201, 209) else 19)
assert seen == set(rows)
assert all(any(x['species'] == s for x in rows.values()) for s in expected - {'DIANCIE','VOLCANION'})
# Existing expansion species, enabled families/forms, and actual battle/overworld assets.
constants = (ROOT/'include/constants/species.h').read_text()
config = (ROOT/'include/config/species_enabled.h').read_text()
for i in range(1,10): assert re.search(rf'#define P_GEN_{i}_POKEMON\s+TRUE', config)
assert re.search(r'#define P_REGIONAL_FORMS\s+TRUE', config) and re.search(r'#define P_CROSS_GENERATION_EVOS\s+TRUE', config)
sources = '\n'.join(p.read_text() for p in (ROOT/'src/data/pokemon/species_info').glob('gen_*_families.h'))
for species in expected:
    assert re.search(r'\bSPECIES_'+species+r'\s*=', constants), species
    block = re.search(r'\[SPECIES_'+species+r'\]\s*=\s*(.*?)(?=\n\s*\[SPECIES_|\Z)',sources,re.S)
    assert block, species
    assert ('OVERWORLD(' in block[1] and '.frontPic' in block[1]) or species in ('FLABEBE_RED','MINIOR_METEOR_RED'), species
for macro in ('FLABEBE_MISC_INFO','MINIOR_METEOR_SPECIES_INFO'):
    start = sources.index('#define '+macro)
    text = sources[start:start+5500]
    assert 'OVERWORLD(' in text and '.frontPic' in text
# All actual table times are generated and legacy rows retain base pointers at every time.
path = ROOT/'tools/wild_encounters/wild_encounters_to_header.py'
spec=importlib.util.spec_from_file_location('wild_encounter_generator', path)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
cfg=module.Config(str(ROOT/'include/config/overworld.h'),str(ROOT/'include/constants/rtc.h'),content)
assert cfg.time_encounters and not cfg.disable_time_fallback and cfg.time_fallback == 'TIME_MORNING'
out=io.StringIO();gen=module.WildEncounterAssembler(out,content,cfg);gen.WriteMacros();gen.WriteEncounters();header=out.getvalue()
for route in base:
    # Variant labels share the same map header, not a duplicate map that could be shadowed.
    marker=f'.mapGroup = MAP_GROUP(MAP_FIRE_OPAL_ROUTE{route}),'
    assert header.count(marker)==1
    group=header.split(marker,1)[1].split('#endif',1)[0]
    for time in ('Morning','Day','Evening','Night'):
        block=group.split(f'[TIME_{time.upper()}] =',1)[1].split('},',1)[0]
        for area, field in (('land_mons','landMonsInfo'),('water_mons','waterMonsInfo')):
            if area not in base[route]:continue
            label=f'gFireOpalRoute{route}'+('_'+time if area in variants.get((route,time),{}) else '')
            cname=area.title().replace('_','')
            assert f'.{field} = &{label}_{cname}Info,' in block,(route,time,area)
# Legacy fallbacks must be retained in the generated header, not hidden in non-morning Dex lookups.
legacy=header.split('.mapGroup = MAP_GROUP(MAP_ROUTE101),',1)[1].split('#endif',1)[0]
for t in ('MORNING','DAY','EVENING','NIGHT'):
    assert '.landMonsInfo = &gRoute101_LandMonsInfo,' in legacy.split(f'[TIME_{t}] =',1)[1].split('},',1)[0]
# Both aquatic maps contain authored water tiles adjoining passable shore.
layout = {x['id']:x for x in json.loads((ROOT/'data/layouts/layouts.json').read_text())['layouts']}
raw=(ROOT/'data/tilesets/primary/fire_opal_coast/metatile_attributes.bin').read_bytes()
attrs=struct.unpack('<'+'H'*(len(raw)//2),raw)
water_counts=[]
for route in (206,209):
    data=layout[f'LAYOUT_FIRE_OPAL_ROUTE{route}'];w,h=data['width'],data['height'];tiles=struct.unpack('<'+'H'*(w*h),(ROOT/data['blockdata_filepath']).read_bytes())
    water={j for j,t in enumerate(tiles) if (t&1023)<len(attrs) and attrs[t&1023]&255 in (16,17,18,20,21)}
    shore=set()
    for i in water:
        x,y=i%w,i//w
        for X,Y in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            j=Y*w+X
            if 0<=X<w and 0<=Y<h and j not in water and tiles[j]&0xc00==0:shore.add(j)
    assert water and shore;water_counts.append((route,len(water),len(shore)))
# Surf gift after fifth badge and retry, no modification of other badge locks.
cantera=(ROOT/'data/maps/FireOpalCiudadCantera_Gym/scripts.inc').read_text()
assert cantera.count('call FireOpalCiudadCantera_Gym_Leader_SurfGift')==2
assert cantera.index('setvar VAR_FIRE_OPAL_GYM_COUNT, 5') < cantera.index('call FireOpalCiudadCantera_Gym_Leader_SurfGift')
assert 'checkitem ITEM_HM_SURF, 1' in cantera and 'checkitemspace ITEM_HM_SURF, 1' in cantera and cantera.count('giveitem ITEM_HM_SURF')==1
# Preserve normal native evolutionary requirements; supply all special-item evolution routes locally.
obsidia=(ROOT/'data/maps/FireOpalCiudadObsidia_Mart/scripts.inc').read_text()
item_config=(ROOT/'include/config/item.h').read_text()
item_data=(ROOT/'src/data/items.h').read_text()
assert re.search(r'#define I_USE_EVO_HELD_ITEMS_FROM_BAG\s+TRUE',item_config)
assert re.search(r'#if I_USE_EVO_HELD_ITEMS_FROM_BAG == TRUE.*?#define EVO_HELD_ITEM_FIELD_FUNC ItemUseOutOfBattle_EvolutionStone',item_data,re.S)
for item in manifest['evolution_items']:
    assert obsidia.count('.2byte '+item+'\n')==1 and item in sources
    block=re.search(r'\['+item+r'\]\s*=\s*\{(.*?)\n    \},',item_data,re.S)
    assert block and ('.fieldUseFunc = ItemUseOutOfBattle_EvolutionStone' in block[1] or '.fieldUseFunc = EVO_HELD_ITEM_FIELD_FUNC' in block[1])
for earlier,item,result in [('SEADRA','DRAGON_SCALE','KINGDRA'),('MAGMAR','MAGMARIZER','MAGMORTAR'),('DUSCLOPS','REAPER_CLOTH','DUSKNOIR'),('LAMPENT','DUSK_STONE','CHANDELURE'),('SUNKERN','SUN_STONE','SUNFLORA')]:
    block=re.search(r'\[SPECIES_'+earlier+r'\]\s*=\s*(.*?)(?=\n\s*\[SPECIES_|\Z)',sources,re.S)
    assert block and f'EVO_ITEM, ITEM_{item}, SPECIES_{result}' in block[1]
assert 'EVO_ITEM, ITEM_SHINY_STONE, SPECIES_FLORGES_ ##FORM' in sources
learn=(ROOT/'src/data/pokemon/level_up_learnsets/gen_9.h').read_text()
for species,move in [('Steenee','STOMP'),('Clobbopus','TAUNT')]:
    assert re.search(r's'+species+r'LevelUpLearnset\[\].*?MOVE_'+move,learn,re.S)
assert 'IF_TIME, TIME_NIGHT' in sources
# Mythicals are scripted, post-Hall of Fame, consent gated, and committed only on capture.
flags=(ROOT/'include/constants/flags.h').read_text()
dex=(ROOT/'src/pokedex_area_screen.c').read_text()
for species,event in manifest['mythical_events'].items():
    route=event['route'];flag=event['flag'];p=ROOT/f'data/maps/FireOpalRoute{route}/scripts.inc';script=p.read_text();label=f'FireOpalRoute{route}_Landmark';block=script.split(label+'::',1)[1].split(label+'_Stock:',1)[0]
    assert f'goto_if_unset FLAG_FIRE_OPAL_HOF_RECORDED, {label}_Stock' in block
    assert f'goto_if_set {flag}, {label}_Stock' in block
    assert 'MSGBOX_YESNO' in block and 'goto_if_eq VAR_RESULT, NO' in block
    assert f'setwildbattle SPECIES_{species}, {event["level"]}' in block
    assert 'special BattleSetup_StartLegendaryBattle' in block and 'specialvar VAR_RESULT, GetBattleOutcome' in block
    assert block.index('goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT')<block.index('setflag '+flag)
    assert script.count('setflag '+flag)==1 and flag in flags and f'SPECIES_{species}' in dex
assert 'case MAP_GROUP_FIRE_OPAL:' in dex
print(f'PASS: all {len(expected)} approved species = {len(rows)} native wild placements + 2 postgame events; {len(variants)} route/time variants, {len(base)} unchanged base routes, exact legacy hash, verified source sprites/forms, native evolution materials and Surf access, generated time/fallback and regional Dex checks')
print('Water tiles / passable shore:',water_counts)
