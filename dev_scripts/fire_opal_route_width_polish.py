"""Narrow over-wide route trails while preserving gate, event and encounter access."""
from pathlib import Path
import argparse, collections, importlib.util, json, shutil, struct, tempfile

ROOT=Path('.')
SCRIPT=ROOT/'dev_scripts/fire_opal_route_redesign.py'
spec=importlib.util.spec_from_file_location('route_design',SCRIPT)
rd=importlib.util.module_from_spec(spec)
spec.loader.exec_module(rd)

PATH_IDS={0x1d0,0x1d1,0x1d2,0x1d8,0x1d9,0x1da,0x1e0,0x1e1,0x1e2}
COAST_EDGE_IDS={0x118,0x119,0x120,0x122,0x128,0x129,0x12a,0x11a}
EDGE={'.PP.':0x1d0,'.PPP':0x1d1,'..PP':0x1d2,'PPP.':0x1d8,'P.PP':0x1da,'PP..':0x1e0,'PP.P':0x1e1,'P..P':0x1e2}
WATER_IDS={0x170,0x123,0x125,0x12b,0x12c,0x12d,0xa1,0xb0,0xb1,0xb2,0xb8,0xba,0xc2}

def words(path):
    data=path.read_bytes()
    assert len(data)%2==0,path
    return list(struct.unpack('<'+'H'*(len(data)//2),data))

def adj(p):
    x,y=p
    return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))

def four_connected(points,current):
    out=[]
    for p,q in zip(points,points[1:]):
        if not out: out.append(p)
        x,y=p;xx,yy=q
        if abs(xx-x)==1 and abs(yy-y)==1:
            bridge=(xx,y)
            if bridge not in current: bridge=(x,yy)
            if bridge in current: out.append(bridge)
        out.append(q)
    if points and not out: out=list(points)
    return out

def expand(points,r,w,h,mask):
    for x,y in points:
        for yy in range(y-r,y+r+1):
            for xx in range(x-r,x+r+1):
                if abs(xx-x)+abs(yy-y)<=r+1 and 0<=xx<w and 0<=yy<h:
                    mask.add((xx,yy))

def make(number,design,layouts):
    name=f'FireOpalRoute{number}'
    mp=ROOT/'data/maps'/name/'map.json'
    data=json.loads(mp.read_bytes())
    layout=layouts[data['layout']]
    w,h=layout['width'],layout['height']
    block=ROOT/layout['blockdata_filepath']
    old=words(block)
    assert len(old)==w*h,(name,len(old),w*h)
    biome=design['biome']
    base=rd.SAND if biome=='desert' else rd.BEACH if biome=='coast' else rd.GRASS
    trail=rd.BEACH if biome=='desert' else rd.SAND if biome=='coast' else rd.TRAIL
    if biome in ('desert','coast'):
        path_cells={(i%w,i//w) for i,v in enumerate(old)
                    if v==trail or (biome=='coast' and (v&1023) in COAST_EDGE_IDS)}
    else:
        path_cells={(i%w,i//w) for i,v in enumerate(old) if (v&1023) in PATH_IDS}
    assert path_cells,(name,'no trail cells found')
    keep=set()
    main_points=set()
    for p,q in zip(design['main'],design['main'][1:]):
        pts=rd.segment(p,q)
        main_points.update(pts)
        expand(four_connected(pts,path_cells),1,w,h,keep)
    branch_junctions=[]
    for branch in design['branches']:
        for p,q in zip(branch,branch[1:]):
            expand(four_connected(rd.segment(p,q),path_cells),0,w,h,keep)
        endpoints=(branch[0],branch[-1])
        junction=min(endpoints,key=lambda p:min(abs(p[0]-x)+abs(p[1]-y) for x,y in main_points))
        branch_junctions.append(junction)
        expand([junction],2,w,h,keep)
    events={(o['x'],o['y']) for o in data['object_events']+data['bg_events']}
    for x,y in events:
        for yy in range(y-2,y+3):
            for xx in range(x-2,x+3):
                if 0<=xx<w and 0<=yy<h: keep.add((xx,yy))
    gates={(x,y) for y in range(h) for x in range(w)
           if (x in (0,w-1) or y in (0,h-1))
           and not (old[y*w+x]&0xc00)
           and (old[y*w+x]&1023) not in WATER_IDS}
    assert gates,(name,'no boundary gates')
    for x,y in gates:
        for yy in range(y-2,y+3):
            for xx in range(x-2,x+3):
                if 0<=xx<w and 0<=yy<h: keep.add((xx,yy))
    keep &= path_cells
    remove={p for p in path_cells-keep if 2<=p[0]<w-2 and 2<=p[1]<h-2}
    new=old[:]
    for x,y in remove: new[y*w+x]=base
    if biome not in ('desert','coast'):
        kept=path_cells-remove
        for x,y in kept:
            if not (2<=x<w-2 and 2<=y<h-2) or (x,y) in events: continue
            i=y*w+x
            new[i]=(new[i]&~1023)|rd.TRAIL
        folder={'gTileset_General':'general',
                'gTileset_FireOpalHighland':'fire_opal_highland',
                'gTileset_FireOpalVolcanic':'fire_opal_volcanic'}[layout['primary_tileset']]
        attrs=words(ROOT/'data/tilesets/primary'/folder/'metatile_attributes.bin')
        assert all(attrs[t]==attrs[rd.TRAIL&1023] for t in EDGE.values()),(name,folder,'edge collision')
        for x,y in kept:
            if not (2<=x<w-2 and 2<=y<h-2) or (x,y) in events: continue
            mask=''.join('P' if (x+dx,y+dy) in kept else '.'
                         for dx,dy in ((0,-1),(1,0),(0,1),(-1,0)))
            if mask in EDGE:
                i=y*w+x
                new[i]=(new[i]&~1023)|EDGE[mask]
    assert all((a&0xfc00)==(b&0xfc00) for a,b in zip(old,new)),(name,'collision/elevation changed')
    for i,(a,b) in enumerate(zip(old,new)):
        if a==b: continue
        p=(i%w,i//w)
        assert p in path_cells,(name,'unexpected changed coordinate',p,hex(a),hex(b))
        assert b==base or (biome not in ('desert','coast') and (b&1023) in set(EDGE.values())|{rd.TRAIL&1023}), (name,'unexpected replacement',p,hex(a),hex(b))
    assert all(old[y*w+x]==new[y*w+x] for x,y in events),(name,'event tile changed')
    assert sum(v in (0x300d,0x3015) for v in old)==sum(v in (0x300d,0x3015) for v in new),(name,'encounter grass changed')
    def walk(x,y):
        if not (0<=x<w and 0<=y<h): return False
        v=new[y*w+x]
        return not (v&0xc00) and (v&1023) not in WATER_IDS
    seen=set()
    start=min(gates)
    if walk(*start):
        queue=collections.deque([start]);seen.add(start)
        while queue:
            for q in adj(queue.popleft()):
                if q not in seen and walk(*q):
                    seen.add(q);queue.append(q)
    assert gates<=seen,(name,'gate connectivity',gates-seen)
    assert all(any(q in seen for q in adj(e)) for e in events),(name,'event access')
    print(name,'biome',biome,'path',len(path_cells),'narrowed',len(remove),
          'kept',len(path_cells)-len(remove),'events',len(events),'gates',len(gates),
          'reachable',len(seen))
    return block,struct.pack('<'+'H'*len(new),*new),old

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--apply',action='store_true')
    ap.add_argument('--routes',nargs='+',type=int,default=list(rd.DESIGNS))
    args=ap.parse_args()
    layouts={x['id']:x for x in json.loads(Path('data/layouts/layouts.json').read_bytes())['layouts']}
    outputs=[make(n,rd.DESIGNS[n],layouts) for n in args.routes]
    if args.apply:
        backup=Path(tempfile.mkdtemp(prefix='fire-opal-route-width-'))
        for p,_,_ in outputs:
            q=backup/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
        for p,b,_ in outputs:p.write_bytes(b)
        print('APPLIED',len(outputs),'route maps; backup',backup)
    else:
        print('DRY RUN PASSED',len(outputs),'route maps; no files changed')

if __name__=='__main__': main()
