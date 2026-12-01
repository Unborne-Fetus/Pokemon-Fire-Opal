"""Move route item balls off trail centerlines while keeping them easy to reach."""
from pathlib import Path
import argparse, collections, importlib.util, json, shutil, struct, tempfile

ROOT=Path('.')
RELOCATIONS={
    201: ((7,12),(6,14)),
    202: ((18,24),(18,23)),
    203: ((6,45),(5,45)),
    204: ((5,28),(6,28)),
    205: ((45,8),(46,8)),
    207: ((5,47),(6,47)),
    208: ((5,6),(6,6)),
    209: ((6,10),(7,10)),
    210: ((9,5),(10,5)),
    211: ((7,25),(6,25)),
    212: ((18,6),(18,5)),
}

def load_route_module():
    spec=importlib.util.spec_from_file_location('route_design',ROOT/'dev_scripts/fire_opal_route_redesign.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def words(path):
    raw=path.read_bytes()
    assert len(raw)%2==0,path
    return struct.unpack('<'+'H'*(len(raw)//2),raw)

def adjacent(point):
    x,y=point
    return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))

def passable(blocks,width,height,point):
    x,y=point
    return 0<=x<width and 0<=y<height and not(blocks[y*width+x]&0xc00)

def flood(blocks,width,height,start):
    queue=collections.deque([start])
    seen={start}
    while queue:
        for point in adjacent(queue.popleft()):
            if point not in seen and passable(blocks,width,height,point):
                seen.add(point)
                queue.append(point)
    return seen

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    rd=load_route_module()
    layouts={x['id']:x for x in json.loads((ROOT/'data/layouts/layouts.json').read_bytes())['layouts']}
    plans=[]
    for number,(old,new) in RELOCATIONS.items():
        path=ROOT/'data/maps'/f'FireOpalRoute{number}'/'map.json'
        data=json.loads(path.read_bytes())
        layout=layouts[data['layout']]
        width,height=layout['width'],layout['height']
        blocks=words(ROOT/layout['blockdata_filepath'])
        trail=set()
        for key in ('main','branches'):
            lines=[rd.DESIGNS[number][key]] if key=='main' else rd.DESIGNS[number][key]
            for line in lines:
                for start,end in zip(line,line[1:]):
                    trail.update(rd.segment(start,end))
        items=[event for event in data['object_events'] if event.get('graphics_id')=='OBJ_EVENT_GFX_ITEM_BALL']
        assert len(items)==1,(number,'expected exactly one item ball',len(items))
        event=items[0]
        current=(event['x'],event['y'])
        assert current in (old,new),(number,'item ball moved to an unexpected tile',current)
        changed=current==old
        if changed:
            assert old in trail,(number,'expected original item to be on trail',old)
        else:
            print(f'Route {number}: item ball already clear at {new}')
        assert new not in trail,(number,'destination is on trail',new)
        other_events={(e['x'],e['y']) for e in data['object_events']+data['bg_events'] if e is not event}
        assert new not in other_events,(number,'destination event collision',new)
        assert passable(blocks,width,height,new),(number,'destination blocked',new,hex(blocks[new[1]*width+new[0]]))
        assert min(abs(new[0]-x)+abs(new[1]-y) for x,y in trail)==1,(number,'destination not adjacent to trail',new)
        if changed:
            event['x'],event['y']=new
        start=rd.DESIGNS[number]['main'][0]
        reached=flood(blocks,width,height,start)
        assert trail<=reached,(number,'trail unreachable')
        assert new in reached,(number,'item not reachable')
        for other in data['object_events']+data['bg_events']:
            point=(other['x'],other['y'])
            assert any(q in reached for q in adjacent(point)),(number,'event inaccessible',point,other.get('script'))
        assert not any((e['x'],e['y']) in trail for e in data['object_events'] if e.get('graphics_id')=='OBJ_EVENT_GFX_ITEM_BALL')
        if changed:
            plans.append((path,(json.dumps(data,indent=2)+'\n').encode()))
            print(f'Route {number}: item ball {old} -> {new}; adjacent to trail, passable, event-free')
    if args.apply:
        if not plans:
            print('NO CHANGES; all item balls are already off the trails')
            return
        backup=Path(tempfile.mkdtemp(prefix='fire-opal-item-clearance-'))
        for path,_ in plans:
            dest=backup/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(path,dest)
        for path,content in plans:
            path.write_bytes(content)
        print('APPLIED; backups:',backup)
    else:
        print('DRY RUN PASSED; no map files changed')

if __name__=='__main__':
    main()
