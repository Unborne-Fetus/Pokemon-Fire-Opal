"""Add native snow-pine groves to open alpine clearings without blocking paths."""
from pathlib import Path
import argparse, collections, importlib.util, json, shutil, struct, tempfile

ROOT=Path('.')
SOURCE='FireOpalSierraNival'
TREE_PATTERN=((0x1d4,0x1d5),(0x1dc,0x1dd),(0x1e4,0x1e5))
PLACEMENTS={
    203: [(2,53),(25,2),(14,42),(2,21),(30,37)],
    210: [(2,39),(2,29),(25,2),(25,43),(13,33),(19,18)],
}
def words(path):
    data=path.read_bytes()
    assert len(data)%2==0,path
    return list(struct.unpack('<'+'H'*(len(data)//2),data))
def adjacent(point):
    x,y=point
    return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def passable(blocks,width,height,point):
    x,y=point
    return 0<=x<width and 0<=y<height and not (blocks[y*width+x]&0xc00)
def flood(blocks,width,height,starts):
    queue=collections.deque(starts);seen=set(starts)
    while queue:
        for point in adjacent(queue.popleft()):
            if point not in seen and passable(blocks,width,height,point):
                seen.add(point);queue.append(point)
    return seen
def load_map(name,layouts):
    data=json.loads((ROOT/'data/maps'/name/'map.json').read_bytes())
    layout=layouts[data['layout']]
    path=ROOT/layout['blockdata_filepath']
    return data,layout,path,layout['width'],layout['height'],words(path)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    layouts={item['id']:item for item in json.loads((ROOT/'data/layouts/layouts.json').read_bytes())['layouts']}
    source,source_layout,_,sw,sh,source_blocks=load_map(SOURCE,layouts)
    sx,sy=10,2
    tree=[source_blocks[(sy+y)*sw+sx+x] for y in range(3) for x in range(2)]
    pattern=tuple(tuple(tree[y*2+x]&1023 for x in range(2)) for y in range(3))
    assert pattern==TREE_PATTERN,('source tree pattern changed',pattern)
    outputs=[]
    for number,positions in PLACEMENTS.items():
        name=f'FireOpalRoute{number}'
        data,layout,path,width,height,old=load_map(name,layouts)
        assert (source_layout['primary_tileset'],source_layout['secondary_tileset'])==(layout['primary_tileset'],layout['secondary_tileset']),(name,'tileset mismatch')
        spec=importlib.util.spec_from_file_location('route_design',ROOT/'dev_scripts/fire_opal_route_redesign.py')
        design_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(design_module)
        design=design_module.DESIGNS[number]
        route=set()
        for key in ('main','branches'):
            lines=[design[key]] if key=='main' else design[key]
            for line in lines:
                for start,end in zip(line,line[1:]):
                    route.update(design_module.segment(start,end))
        protected=set()
        for x,y in route:
            for yy in range(y-2,y+3):
                for xx in range(x-2,x+3):
                    if 0<=xx<width and 0<=yy<height:protected.add((xx,yy))
        for x,y,w,h in design['formations']:
            protected.update((xx,yy) for yy in range(y-1,y+h+1) for xx in range(x-1,x+w+1) if 0<=xx<width and 0<=yy<height)
        events={(event['x'],event['y']) for event in data['object_events']+data['bg_events']}
        for x,y in events:
            for yy in range(y-2,y+3):
                for xx in range(x-2,x+3):
                    if 0<=xx<width and 0<=yy<height:protected.add((xx,yy))
        new=old[:]
        added=0
        for x,y in positions:
            cells={(xx,yy) for yy in range(y,y+3) for xx in range(x,x+2)}
            assert x>=2 and y>=2 and x+2<=width-2 and y+3<=height-2,(name,'margin',x,y)
            assert not(cells&protected),(name,'path/event/formation buffer overlap',cells&protected)
            assert not(cells&events),(name,'event overlap',cells&events)
            already_present=all(old[(y+yy)*width+x+xx]==tree[yy*2+xx] for yy in range(3) for xx in range(2))
            if already_present:
                print(f'{name}: snow-pine grove already present at {(x,y)}')
                continue
            assert all((old[yy*width+xx]&1023) in (0x1,0x71) and not(old[yy*width+xx]&0xc00) for xx,yy in cells),(name,'grove is not on open snow floor',x,y)
            for yy in range(3):
                for xx in range(2):
                    new[(y+yy)*width+x+xx]=tree[yy*2+xx]
            added+=6
        gates={(x,y) for y in range(height) for x in range(width) if (x in (0,width-1) or y in (0,height-1)) and passable(new,width,height,(x,y))}
        assert gates and gates<=flood(new,width,height,{min(gates)}),(name,'gate connectivity')
        start,end=design['main'][0],design['main'][-1]
        assert passable(new,width,height,start) and passable(new,width,height,end)
        reachable=flood(new,width,height,{start})
        assert end in reachable and route<=reachable,(name,'route disconnected')
        assert all(any(point in reachable for point in adjacent(event)) for event in events),(name,'event inaccessible')
        tree_ids={tile for row in TREE_PATTERN for tile in row}
        assert sum((v&1023) in tree_ids for v in new)==sum((v&1023) in tree_ids for v in old)+added
        if new!=old: outputs.append((path,struct.pack('<'+'H'*len(new),*new)))
        print(f'{name}: placements={len(positions)}, added_tiles={added}; gates={len(gates)}, events={len(events)}, reachable={len(reachable)}')
    if args.apply:
        backup=Path(tempfile.mkdtemp(prefix='fire-opal-snow-pines-'))
        for path,data in outputs:
            target=backup/path;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,target)
        for path,data in outputs:path.write_bytes(data)
        print('APPLIED; backups:',backup)
    else:
        print('DRY RUN PASSED; no files changed')
if __name__=='__main__':main()
