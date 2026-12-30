#!/usr/bin/env python3
"""Audit authored Fire Opal maps and progression scripts without running the ROM."""
import json
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[2]
MAPS = ROOT / 'data/maps'
layouts = {d['id']: d for d in json.loads((ROOT / 'data/layouts/layouts.json').read_text())['layouts']}
maps = {d['id']: d for path in MAPS.glob('*/map.json')
        for d in [json.loads(path.read_text(encoding='utf-8-sig'))]}
region = {k: d for k, d in maps.items() if k.startswith('MAP_FIRE_OPAL_')}
assert len(region) >= 91
group = json.loads((MAPS / 'map_groups.json').read_text())['gMapGroup_FireOpal']
assert set(group) == {d['name'] for d in region.values()}
reverse = dict(up='down', down='up', left='right', right='left')
warp_count = seam_count = scripted_count = 0
for map_id, data in region.items():
    layout = layouts[data['layout']]
    w, h = layout['width'], layout['height']
    for category in ('warp_events', 'object_events', 'bg_events', 'coord_events'):
        for event in data.get(category, []):
            assert 0 <= event['x'] < w and 0 <= event['y'] < h, (map_id, category, event)
    for event in data['warp_events']:
        dest = maps[event['dest_map']]
        idx = int(event['dest_warp_id'])
        assert 0 <= idx < len(dest['warp_events']), (map_id, event)
        back = dest['warp_events'][idx]
        # League rooms deliberately exit on the island, not into the preceding room.
        league_exit = map_id.startswith('MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM') and event['dest_map'] == 'MAP_FIRE_OPAL_ISLA_CORONA'
        assert back['dest_map'] == map_id or league_exit, (map_id, event, back)
        warp_count += 1
    for connection in data.get('connections') or []:
        neighbor = maps[connection['map']]
        assert any(other['map'] == map_id and other['direction'] == reverse[connection['direction']]
                   and other['offset'] == -connection['offset'] for other in neighbor.get('connections') or []), (map_id, connection)
        seam_count += 1
    script = (MAPS / data['name'] / 'scripts.inc').read_text()
    for target, x, y in re.findall(r'(?m)^\s*warp (MAP_\w+), (\d+), (\d+)\s*$', script):
        x, y = int(x), int(y)
        tile = layouts[maps[target]['layout']]
        tw, th = tile['width'], tile['height']
        assert 0 <= x < tw and 0 <= y < th, (map_id, target, x, y)
        grid = struct.unpack('<' + 'H' * (tw * th), (ROOT / tile['blockdata_filepath']).read_bytes())
        assert not grid[y * tw + x] & 0xC00, (map_id, target, x, y)
        scripted_count += 1

def get_scripts(name):
    return (MAPS / name / 'scripts.inc').read_text()

gyms = ('OasisLucero', 'CiudadEspiga', 'SierraNival', 'CiudadNeblina',
         'CiudadCantera', 'BahiaDorada', 'PuertoVigia', 'CiudadObsidia')
for number, town in enumerate(gyms, 1):
    name = 'FireOpal' + town + '_Gym'
    script = get_scripts(name)
    leader = script.split(name + '_Leader::', 1)[1].split(name + '_Leader_Award::', 1)[0]
    assert f'goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, {number}, ' in leader
    if number > 1:
        assert f'goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, {number - 1}, ' in leader
    assert f'trainerbattle_single TRAINER_FIRE_OPAL_GYM{number}, ' in leader
    assert re.search(rf'{name}_Leader_Award::\s+setvar VAR_FIRE_OPAL_GYM_COUNT, {number}\b', script)
for number in range(1, 6):
    script = get_scripts(f'FireOpalIslaCorona_LeagueRoom{number}')
    assert 'goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8,' in script
    assert 'goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL,' in script
    assert 'goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED,' in script
    if number > 1:
        assert f'goto_if_lt VAR_FIRE_OPAL_LEAGUE_COUNT, {number - 1}, ' in script
    assert f'setvar VAR_FIRE_OPAL_LEAGUE_COUNT, {number}' in script
print(f'PASS: {len(region)} maps, {warp_count} door warps, {seam_count} directional seams, '
      f'{scripted_count} scripted warp landings, 8 gym and 5 League gates')
