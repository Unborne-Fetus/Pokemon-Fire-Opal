"""Deterministic import of exact individually approved 104 private sprite designs.
Source archive files are verified against owner manifest; no network required.
Apply only to clean strict-71 baseline. Use native profile JSON for editable names/types.
"""
import json, pathlib, hashlib, collections, zipfile, io, re, sys, textwrap
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2]
source, archive=map(pathlib.Path,sys.argv[1:3])
m=json.loads(source.read_text()); z=zipfile.ZipFile(archive); profile=json.loads((R/'tools/fire_opal/fakemon_profiles.json').read_text())
assert m['approved_count']==len(m['items'])==104 and len({x['candidate_id'] for x in m['items']})==104
assert set(profile)=={i['family'] for i in m['items']}
def asset(i,key):
 a=i['assets'][key];b=z.read(a['file']);assert len(b)==a['size'] and hashlib.sha256(b).hexdigest()==a['sha256'];return b
def image(i,key):return Image.open(io.BytesIO(asset(i,key)))
def pal(data):return [tuple(map(int,x.split())) for x in data.decode().splitlines()[3:]]
def save(p,data):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
def write(rel,txt):save(R/rel,txt.encode())
def edit(rel,old,new):
 p=R/rel;s=p.read_text();assert s.count(old)==1,(rel,old,s.count(old));p.write_text(s.replace(old,new))
def append(rel,s):
 p=R/rel;p.write_text(p.read_text()+'\n'+s)
def stage(i):return {'base':0,'stage_1':1,'stage_2':2}[i['stage']]
def sym(i):return f'FO_{i["rank"]:03}'
def suffix(i):return f'FireOpal{i["rank"]:03}'
def rgbdist(a,b):return sum((x-y)**2 for x,y in zip(a,b))
myrole={'balanced':[1,1,1,1,1,1],'swift':[0.95,1.05,.82,1.35,1.05,.78],'tank':[1.16,.95,1.35,.55,.85,1.14],'physical':[1.02,1.36,1.03,.98,.66,.95],'special':[.99,.68,.86,1.02,1.37,1.08]}
# Native existing moves and sensible progression: no fabricated attacks.
moves={
'GRASS':['ABSORB','RAZOR_LEAF','MEGA_DRAIN','MAGICAL_LEAF','SEED_BOMB','GIGA_DRAIN','LEAF_STORM'],
'GROUND':['MUD_SLAP','MUD_SHOT','BULLDOZE','DIG','EARTH_POWER','EARTHQUAKE','HIGH_HORSEPOWER'],
'WATER':['WATER_GUN','AQUA_JET','WATER_PULSE','BRINE','AQUA_TAIL','SURF','HYDRO_PUMP'],
'FLYING':['GUST','PECK','WING_ATTACK','AERIAL_ACE','AIR_CUTTER','AIR_SLASH','BRAVE_BIRD'],
'STEEL':['METAL_CLAW','METAL_SOUND','MIRROR_SHOT','IRON_HEAD','FLASH_CANNON','IRON_DEFENSE','HEAVY_SLAM'],
'ROCK':['ROCK_THROW','ROCK_TOMB','SMACK_DOWN','ROCK_SLIDE','POWER_GEM','STONE_EDGE','ANCIENT_POWER'],
'DRAGON':['TWISTER','DRAGON_BREATH','DRAGON_TAIL','BREAKING_SWIPE','DRAGON_CLAW','DRAGON_PULSE','OUTRAGE'],
'FAIRY':['FAIRY_WIND','DISARMING_VOICE','DRAINING_KISS','CHARM','PLAY_ROUGH','DAZZLING_GLEAM','MOONBLAST'],
'FIRE':['EMBER','FIRE_FANG','FLAME_CHARGE','FIRE_SPIN','LAVA_PLUME','FLAMETHROWER','FIRE_BLAST'],
'POISON':['POISON_STING','ACID','POISON_FANG','VENOSHOCK','SLUDGE','POISON_JAB','SLUDGE_BOMB'],
'GHOST':['ASTONISH','LICK','NIGHT_SHADE','SHADOW_SNEAK','SHADOW_CLAW','SHADOW_BALL','PHANTOM_FORCE'],
'BUG':['STRUGGLE_BUG','BUG_BITE','FURY_CUTTER','SIGNAL_BEAM','X_SCISSOR','BUG_BUZZ','LUNGE'],
'ICE':['POWDER_SNOW','ICE_SHARD','ICY_WIND','ICE_FANG','AURORA_BEAM','ICE_BEAM','BLIZZARD'],
'DARK':['BITE','ASSURANCE','FEINT_ATTACK','SNARL','CRUNCH','DARK_PULSE','NIGHT_SLASH'],
'PSYCHIC':['CONFUSION','PSYBEAM','PACING','PSYSHOCK','ZEN_HEADBUTT','PSYCHIC','FUTURE_SIGHT'],
'ELECTRIC':['THUNDER_SHOCK','SPARK','ELECTRO_BALL','SHOCK_WAVE','DISCHARGE','THUNDERBOLT','THUNDER'],
'FIGHTING':['ROCK_SMASH','LOW_KICK','FORCE_PALM','BRICK_BREAK','DRAIN_PUNCH','AURA_SPHERE','CLOSE_COMBAT']}
# Fix only names that don't exist in this exact engine; no invented unavailable move accepted.
moves['PSYCHIC'][2]='CONFUSE_RAY'
move_defs=(R/'include/constants/moves.h').read_text()
for t,ms in moves.items():
 for move in ms:assert re.search(r'\bMOVE_'+move+r'\b',move_defs),(t,move)
abilities={'GRASS':'OVERGROW','GROUND':'SAND_VEIL','WATER':'WATER_VEIL','FLYING':'KEEN_EYE','STEEL':'STURDY','ROCK':'ROCK_HEAD','DRAGON':'SHED_SKIN','FAIRY':'CUTE_CHARM','FIRE':'FLAME_BODY','POISON':'POISON_POINT','GHOST':'CURSED_BODY','BUG':'SWARM','ICE':'SNOW_CLOAK','DARK':'INNER_FOCUS','PSYCHIC':'SYNCHRONIZE','ELECTRIC':'STATIC','FIGHTING':'GUTS'}
colors={'GRASS':'GREEN','GROUND':'BROWN','WATER':'BLUE','FLYING':'WHITE','STEEL':'GRAY','ROCK':'BROWN','DRAGON':'BLUE','FAIRY':'PINK','FIRE':'RED','POISON':'PURPLE','GHOST':'PURPLE','BUG':'GREEN','ICE':'WHITE','DARK':'BLACK','PSYCHIC':'PURPLE','ELECTRIC':'YELLOW','FIGHTING':'BROWN'}
# Safe native palette: remap icon colors only, no change to battle source art.
iconpals=[pal(p.read_bytes()) for p in sorted((R/'graphics/pokemon/icon_palettes').glob('*.pal'))]
assert all(len(p)==16 for p in iconpals)
rows=[];byfamily=collections.defaultdict(list)
for i in m['items']:byfamily[i['family']].append(i)
for a in byfamily.values():a.sort(key=stage)
for i in sorted(m['items'],key=lambda x:x['rank']):
 p=profile[i['family']];s=stage(i);chain=byfamily[i['family']];n=chain.index(i)
 # Missing approved stages never linked through an unapproved design.
 prev=next((x for x in chain if stage(x)==s-1),None);nxt=next((x for x in chain if stage(x)==s+1),None)
 nstat=310 if s==0 and nxt else 390 if s==0 else (420 if nxt else 470) if s==1 else 525
 # Full final-stage dragons are powerful but not pseudo-legendary.
 if 'DRAGON' in p['types'] and s==2:nstat=535
 if s==0 and not nxt:nstat=370
 weights=myrole[p['role']];stats=[round(nstat*w/sum(weights)) for w in weights];stats[0]+=nstat-sum(stats)
 # Source pixels exactly match palette-indexed and RGBA files from both forms.
 norm=pal(asset(i,'normal.pal'));shiny=pal(asset(i,'shiny.pal'))
 assert len(norm)==len(shiny)==16
 for side in ['front','back']:
  a=image(i,side+'.png');b=image(i,side+'_nobg.png');c=image(i,side+'_shiny_nobg.png')
  assert a.mode=='P' and a.size==b.size==c.size==(64,64)
  assert all((v==0 and x[3]==0 and y[3]==0) or (v>0 and x==(norm[v]+(255,)) and y==(shiny[v]+(255,))) for v,x,y in zip(a.getdata(),b.getdata(),c.getdata())),i['rank']
 path=R/'graphics/pokemon/fire_opal'/sym(i).lower()
 for key in ['front.png','back.png','anim_front.png','normal.pal','shiny.pal','footprint.png']:
  save(path/key,asset(i,key))
 # Use exact native indexed source anim frames with source palette, no generated creature art.
 a=image(i,'anim_front.png');assert a.size==(64,128) and a.mode=='P' and max(a.getdata())<16
 # Native 2-frame icon: closest color mapping to one of six engine palettes; shape preserved.
 a=image(i,'icon.png');assert a.mode=='P' and a.size==(32,64)
 ap=[tuple(a.getpalette()[j:j+3]) for j in range(0,len(a.getpalette()),3)];ix=collections.Counter(a.getdata());scores=[];maps=[]
 for gp in iconpals:
  mapping={0:0}|{j:min(range(1,16),key=lambda k:rgbdist(ap[j],gp[k])) for j in ix if j}
  scores.append(sum(ix[j]*rgbdist(ap[j],gp[mapping[j]]) for j in ix if j));maps.append(mapping)
 iconbank=min(range(6),key=lambda n:scores[n]);ic=Image.new('P',a.size);ic.putpalette([c for rgb in iconpals[iconbank] for c in rgb]+[0]*(768-48));ic.putdata([maps[iconbank][j] for j in a.getdata()]);ic.save(path/'icon.png')
 # Owner archive lacks walk sheets; derive native 6-frame sheet from actual front/back art.
 # South/front+source animation, north/back+1px bounce; west-oriented 3/4 front and source anim, east native mirror.
 # No invented characters, placeholders or substitute artwork.
 f=image(i,'front.png');b=image(i,'back.png');an=image(i,'anim_front.png').crop((0,64,64,128))
 def small(im,bob=0,mirror=False):
  # Resize from whole 64x64 canvas with nearest-neighbor; keep source index arrangement.
  if mirror:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  q=im.resize((32,32),Image.Resampling.NEAREST)
  if bob:
   v=Image.new('P',(32,32),0);v.putpalette(q.getpalette());v.paste(q,(0,-bob));q=v
  return q
 ow=Image.new('P',(192,32));ow.putpalette([c for rgb in norm for c in rgb]+[0]*(768-48))
 for j,q in enumerate([small(f),small(an),small(b),small(b,1),small(f,0,True),small(an,0,True)]):ow.paste(q,(j*32,0))
 ow.save(path/'overworld.png')
 # Match stage progression. First obtainable approved link, not implied missing relatives.
 stype=p['types'];route=p['route'];root=prev is None
 if root and s==2 and route<205:route=205
 evo=(sym(nxt), (19 if s==0 and len(chain)==3 else 27 if s==0 else 37)) if nxt else None
 # For late high-level route base stage, next level still evolves normally; no extra item needed.
 level_moves=[(1,'TACKLE'),(1,moves[stype[0]][0])]
 if len(stype)==2:level_moves.append((5,moves[stype[1]][0]))
 for j,lvl in enumerate([9,15,21,29,37,45,53]):
  if j<6:level_moves.append((lvl,moves[stype[0]][j+1]))
  if len(stype)==2 and j<6:level_moves.append((lvl+3,moves[stype[1]][j+1]))
 if len(stype)==1:level_moves += [(12,'QUICK_ATTACK'),(25,'PROTECT'),(42,'SUBSTITUTE')]
 level_moves=sorted({move:(level,move) for level,move in level_moves}.values())
 row={'rank':i['rank'],'candidate_id':i['candidate_id'],'family':i['family'],'stage':i['stage'],'source_front_sha256':i['assets']['front_nobg.png']['sha256'],'source_types':i['source_types'],'theme':i['theme'],'species':sym(i),'name':p['names'][s],'types':stype,'category':p['category'],'stats':stats,'bst':sum(stats),'icon_palette':iconbank,'route_preference':route,'wild_root':root,'evolution':evo,'moves':level_moves,'height':max(3,5+s*7+(3 if 'DRAGON' in stype else 0)),'weight':50+s*210+(s*100 if p['role']=='tank' else 0)}
 rows.append(row)
assert len({r['name'] for r in rows})==104
# Stable species and national indices; preserve original 71 and original official ranges.
ids='\n'.join('    SPECIES_'+r['species']+',' for r in rows)
edit('include/constants/species.h','    // Add any custom species between here and SPECIES_CUSTOM_END','    // Fire Opal approved art, stable identifiers by original card rank.\n'+ids)
nat='\n'.join('    NATIONAL_DEX_'+r['species']+',' for r in rows)
edit('include/constants/pokedex.h','    NATIONAL_DEX_PECHARUNT,','    NATIONAL_DEX_PECHARUNT,\n'+nat)
edit('include/constants/pokedex.h','#if P_GEN_9_POKEMON == TRUE\n    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_PECHARUNT','#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)\n    #define NATIONAL_DEX_COUNT NATIONAL_DEX_'+rows[-1]['species']+'\n#elif P_GEN_9_POKEMON == TRUE\n    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_PECHARUNT')
# Original SaveBlock1 dex flag widths remain unchanged; extension in retired SB2 field.
edit('include/global.h','#define NUM_DEX_FLAG_BYTES ROUND_BITS_TO_BYTES(POKEMON_SLOTS_NUMBER)','#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)\n#define NUM_DEX_FLAG_BYTES ROUND_BITS_TO_BYTES(NATIONAL_DEX_PECHARUNT + 1)\n#else\n#define NUM_DEX_FLAG_BYTES ROUND_BITS_TO_BYTES(POKEMON_SLOTS_NUMBER)\n#endif')
edit('include/config/general.h','#define FIRE_OPAL_ROSTER_COUNT 71','#define FIRE_OPAL_ROSTER_COUNT 175\n#define FIRE_OPAL_FAKEMON_COUNT 104')
edit('src/fire_opal_roster.c','    SPECIES_VOLCANION,\n};','    SPECIES_VOLCANION,\n'+'\n'.join('    SPECIES_'+r['species']+',' for r in rows)+'\n};')
# Native graphics, record rows, movepools.
gfx=[];owtabs=[];learn=[];records=[]
for r in rows:
 key=r['species'];tag=f'FireOpal{r["rank"]:03}';folder='graphics/pokemon/fire_opal/'+key.lower();tp=r['types'];p=profile[r['family']]
 gfx += [f'const u32 gMonFrontPic_{tag}[] = INCGFX_U32("{folder}/anim_front.png", ".4bpp.smol");',f'const u16 gMonPalette_{tag}[] = INCGFX_U16("{folder}/normal.pal", ".gbapal");',f'const u32 gMonBackPic_{tag}[] = INCGFX_U32("{folder}/back.png", ".4bpp.smol");',f'const u16 gMonShinyPalette_{tag}[] = INCGFX_U16("{folder}/shiny.pal", ".gbapal");',f'const u8 gMonIcon_{tag}[] = INCGFX_U8("{folder}/icon.png", ".4bpp");',f'#if P_FOOTPRINTS\nconst u8 gMonFootprint_{tag}[] = INCGFX_U8("{folder}/footprint.png", ".1bpp");\n#endif',f'#if OW_POKEMON_OBJECT_EVENTS\nconst u32 gObjectEventPic_{tag}[] = INCGFX_COMP("{folder}/overworld.png", ".4bpp", "-mwidth 4 -mheight 4");\n#endif']
 owtabs.append(f'static const struct SpriteFrameImage sPicTable_{tag}[] = {{overworld_ascending_frames(gObjectEventPic_{tag}, 4, 4),}};')
 learn.append(f'static const struct LevelUpMove s{tag}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({lvl:2}, MOVE_{mv}),\n' for lvl,mv in r['moves'])+'    LEVEL_UP_END\n};')
 teach=set(mv for _,mv in r['moves'])|{'PROTECT','SUBSTITUTE','REST','SLEEP_TALK','FACADE','ENDURE','RETURN'}
 # Include broadly available type teaching specifically native data; no all-TM privilege.
 learn.append(f'static const u16 s{tag}TeachableLearnset[] = {{'+','.join('MOVE_'+x for x in sorted(teach))+',MOVE_UNAVAILABLE};')
 statfields=['HP','Attack','Defense','Speed','SpAttack','SpDefense']
 ev=statfields[max(range(6),key=lambda j:r['stats'][j])]
 cat=r['category'];theme=r['theme'].replace('"','').replace("’","'");theme=re.sub(r'[^ -~]','',theme)
 # 4 lines, max 28 ASCII glyphs. Descriptions provisional from source theme, no generated art.
 desc='\\n'.join(textwrap.wrap(theme,28)[:4]).rstrip('.,')+'.'
 desc=desc.replace('\\','\\').replace('"','')
 s={'base':0,'stage_1':1,'stage_2':2}[r['stage']]
 evo=f'.evolutions = EVOLUTION({{EVO_LEVEL, {r["evolution"][1]}, SPECIES_{r["evolution"][0]}}}),' if r['evolution'] else ''
 records.append(f'''    [SPECIES_{key}] = {{
        {', '.join('.base'+k+' = '+str(v) for k,v in zip(statfields,r['stats']))},
        .types = MON_TYPES({', '.join('TYPE_'+t for t in tp)}),
        .catchRate = {170 if s==0 else 90 if s==1 else 45}, .expYield = {68 if s==0 else 138 if s==1 else 220}, .evYield_{ev} = {1 if s==0 else 2 if s==1 else 3},
        .genderRatio = PERCENT_FEMALE(50), .eggCycles = 20, .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_SLOW, .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = {{ ABILITY_{abilities[tp[0]]}, ABILITY_{abilities[tp[-1]]}, ABILITY_NONE }},
        .bodyColor = BODY_COLOR_{colors[tp[0]]},
        .speciesName = _("{r['name']}"), .cryId = CRY_NONE, .natDexNum = NATIONAL_DEX_{key},
        .categoryName = _("{cat}"), .height = {r['height']}, .weight = {r['weight']},
        .description = COMPOUND_STRING("{desc}"),
        .pokemonScale = 256, .trainerScale = 256,
        .frontPic = gMonFrontPic_{tag}, .backPic = gMonBackPic_{tag},
        .frontPicSize = MON_COORDS_SIZE(64, 64), .backPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0, .backPicYOffset = 0,
        .frontAnimFrames = sAnims_TwoFramePlaceHolder, .backAnimId = BACK_ANIM_NONE,
        .palette = gMonPalette_{tag}, .shinyPalette = gMonShinyPalette_{tag},
        .iconSprite = gMonIcon_{tag}, .iconPalIndex = {r['icon_palette']},
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 0, SHADOW_SIZE_M)
        FOOTPRINT({tag})
        OVERWORLD(sPicTable_{tag}, SIZE_32x32, SHADOW_SIZE_M, TRACKS_FOOT, sAnimTable_Following, gMonPalette_{tag}, gMonShinyPalette_{tag})
        .levelUpLearnset = s{tag}LevelUpLearnset, .teachableLearnset = s{tag}TeachableLearnset,
        .eggMoveLearnset = sNoneEggMoveLearnset,
        {evo}
    }},''')
write('src/data/graphics/fire_opal_fakemon.h','\n'.join(gfx)+'\n')
append('src/data/graphics/pokemon.h','#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)\n#include "fire_opal_fakemon.h"\n#endif')
write('src/data/object_events/fire_opal_fakemon.h','\n'.join(owtabs)+'\n')
append('src/data/object_events/object_event_pic_tables_followers.h','#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD) && OW_POKEMON_OBJECT_EVENTS\n#include "fire_opal_fakemon.h"\n#endif')
write('src/data/pokemon/fire_opal_fakemon_learnsets.h','\n'.join(learn)+'\n')
edit('src/pokemon.c','#include "data/pokemon/species_info.h"','#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)\n#include "data/pokemon/fire_opal_fakemon_learnsets.h"\n#endif\n#include "data/pokemon/species_info.h"')
write('src/data/pokemon/species_info/fire_opal_fakemon.h','\n'.join(line.rstrip() for line in '\n'.join(records).splitlines())+'\n')
edit('src/data/pokemon/species_info.h','    #include "species_info/gen_9_families.h"','    #include "species_info/gen_9_families.h"\n#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)\n    #include "species_info/fire_opal_fakemon.h"\n#endif')
# Allocate only real duplicated official slots. Preserve all 71 current approved species in active time variants.
wildpath=R/'src/data/wild_encounters.json';data=json.loads(wildpath.read_text());enc=data['wild_encounter_groups'][0]['encounters']
regions=[e for e in enc if e.get('map','').startswith('MAP_FIRE_OPAL_ROUTE')]
counts=collections.Counter(r['species'] for e in regions for t in e.values() if isinstance(t,dict) for r in t['mons'])
baseline=set(counts);modified=[]
# Prefer day/evening/night because base fallback may not execute when explicit variants exist.
rootrows=[r for r in rows if r['wild_root']]
for r in sorted(rootrows,key=lambda x:(-x['bst'],x['rank'])):
 target=r['route_preference'];s={'base':0,'stage_1':1,'stage_2':2}[r['stage']]
 if s==2 and target<205:target=208
 candidates=[]
 for e in regions:
  route=int(re.search(r'Route(\d+)',e['base_label'])[1])
  if s==2 and route in (201,202,203,204,209,210):continue
  if s==1 and route in (201,209):continue
  # Active explicit slots preferred; retain at least one per stock species and avoid high-frequency slot 0-2.
  for terrain,t in e.items():
   if not isinstance(t,dict):continue
   water='WATER' in r['types'] and r['category'] not in ('Reef Fox','Coral Lemur')
   if terrain=='water_mons' and not water:continue
   local=collections.Counter(v['species'] for v in t['mons'])
   for j,slot in enumerate(t['mons']):
    old=slot['species']
    if old not in baseline or counts[old]<=3:continue
    # Prefer duplicate same-table species, then high global duplication, then native habitat and moderate rarity.
    score=(0 if route==target else 9+abs(route-target)*2)+(0 if '_' in e['base_label'] else 4)+(0 if (water and terrain=='water_mons') or (not water and terrain=='land_mons') else 5)+(0 if j>=3 else 8)+(0 if local[old]>1 else 5)-min(counts[old],20)/10
    candidates.append((score,e['base_label'],terrain,j,slot,route))
 assert candidates,r
 _,label,terrain,j,slot,route=min(candidates,key=lambda x:x[:4]);old=slot['species'];counts[old]-=1;slot['species']='SPECIES_'+r['species'];counts[slot['species']]+=1
 r['wild']={'table':label,'method':terrain,'slot':j,'levels':[slot['min_level'],slot['max_level']],'replaced_duplicate':old};modified.append(r['species'])
assert set(modified)=={r['species'] for r in rows if r['wild_root']} and all(counts[x]>0 for x in baseline)
wildpath.write_text(json.dumps(data,indent=2)+'\n')
write('tools/fire_opal/fakemon_registry.json',json.dumps({'schema':1,'source_archive_sha256':m['source_archive_sha256'],'count':104,'official_count':71,'rows':rows},indent=2)+'\n')
print('Generated',len(rows),'native species records,',len(rootrows),'direct wild roots,',len(rows)-len(rootrows),'evolution-only, source art verified, official wild species retained.')

# Apply the reviewed encounter/BST refinement on every deterministic fresh import.
import subprocess
subprocess.run([sys.executable,str(R/"tools/fire_opal/rebalance_fakemon_roots.py")],check=True)
