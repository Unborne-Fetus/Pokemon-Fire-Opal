"""Deterministic append of the exact owner-approved candidates from the exact selected noncontiguous pages.
Source archive files are verified against owner manifest; no network required.
Apply only to the checked 630-species (550 custom) private candidate. Use native profile JSON for editable names/types.
"""
import json, pathlib, hashlib, collections, zipfile, io, re, sys, textwrap
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2]
source, archive=map(pathlib.Path,sys.argv[1:3])
m=json.loads(source.read_text()); z=zipfile.ZipFile(archive); profile=json.loads((R/'tools/fire_opal/fakemon_profiles_836.json').read_text());prior=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text());oldrows=prior['rows'];assert len(oldrows)==550
N=m["approved_count"];T=630+N;C=550+N
assert N==206 and C==756, "Only exact selected 206 approvals."
assert "FO_CUSTOM_TAIL_FLAG_BYTES 32" in (R/"src/fire_opal_roster.c").read_text(), "Apply independently checked save extension before this import."
reserve=json.loads(pathlib.Path(sys.argv[3]).read_text());reserve=reserve["selected"]
assert len(reserve)==N and len({x["id"] for x in reserve})==N
assert all(0<x["id"]<1573 and x["id"]!=1435 for x in reserve)
assert m['approved_count']==len(m['items'])==N and len({x['candidate_id'] for x in m['items']})==N and not ({x['candidate_id'] for x in m['items']} & {x['candidate_id'] for x in oldrows})
assert {x['rank'] for x in m['items']}==set(range(1291,1497))
assert all(x.get("zeroRowSha256")=="44b8aa4d28701168922acf61435ea4bb442f97b0b14ad7a2510ed68874ee2a72" for x in reserve)
assert set(profile)=={i['family'] for i in m['items']}
assert not ({i['family'] for i in m['items']} & {r['family'] for r in oldrows}), 'Cross-batch existing family needs careful separate append-only evolution plan, not blanket import.'
def asset(i,key):
 a=i['assets'][key];b=z.read(a['file']);assert len(b)==a['size'] and hashlib.sha256(b).hexdigest()==a['sha256']
 if 'corrected_file' in a:
  b=(source.parent/a['corrected_file']).read_bytes();assert len(b)==a['corrected_size'] and hashlib.sha256(b).hexdigest()==a['corrected_sha256']
 return b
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
moves['NORMAL']=['QUICK_ATTACK','SWIFT','HEADBUTT','SLAM','BODY_SLAM','HYPER_VOICE','DOUBLE_EDGE']
move_defs=(R/'include/constants/moves.h').read_text()
for t,ms in moves.items():
 for move in ms:assert re.search(r'\bMOVE_'+move+r'\b',move_defs),(t,move)
abilities={'NORMAL':'KEEN_EYE','GRASS':'OVERGROW','GROUND':'SAND_VEIL','WATER':'WATER_VEIL','FLYING':'KEEN_EYE','STEEL':'STURDY','ROCK':'ROCK_HEAD','DRAGON':'SHED_SKIN','FAIRY':'CUTE_CHARM','FIRE':'FLAME_BODY','POISON':'POISON_POINT','GHOST':'CURSED_BODY','BUG':'SWARM','ICE':'SNOW_CLOAK','DARK':'INNER_FOCUS','PSYCHIC':'SYNCHRONIZE','ELECTRIC':'STATIC','FIGHTING':'GUTS'}
colors={'NORMAL':'BROWN','GRASS':'GREEN','GROUND':'BROWN','WATER':'BLUE','FLYING':'WHITE','STEEL':'GRAY','ROCK':'BROWN','DRAGON':'BLUE','FAIRY':'PINK','FIRE':'RED','POISON':'PURPLE','GHOST':'PURPLE','BUG':'GREEN','ICE':'WHITE','DARK':'BLACK','PSYCHIC':'PURPLE','ELECTRIC':'YELLOW','FIGHTING':'BROWN'}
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
 # Owner alpha reference is an exact manifest-matched sibling; native index 0 always transparent.
 from sprite_alpha_guard import icon_from_owner, validate_sprite
 iconbank,ic=icon_from_owner(image(i,'icon.png'),image(i,'icon_nobg.png'),iconpals)
 ic.save(path/'icon.png')
 for side in ('front','back'):
  validate_sprite(image(i,side+'.png'),image(i,side+'_nobg.png'))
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
 if root and s==2 and route<208:route=212
 evo=(sym(nxt), (19 if s==0 and len(chain)==3 else 27 if s==0 else 37)) if nxt else None
 # For late high-level route base stage, next level still evolves normally; no extra item needed.
 level_moves=[(1,'TACKLE'),(1,moves[stype[0]][0])]
 if len(stype)==2:level_moves.append((5,moves[stype[1]][0]))
 for j,lvl in enumerate([9,15,21,29,37,45,53]):
  if j<6:level_moves.append((lvl,moves[stype[0]][j+1]))
  if len(stype)==2 and j<6:level_moves.append((lvl+3,moves[stype[1]][j+1]))
 if len(stype)==1:level_moves += [(12,'QUICK_ATTACK'),(25,'PROTECT'),(42,'SUBSTITUTE')]
 level_moves=sorted({move:(level,move) for level,move in level_moves}.values())
 row={'rank':i['rank'],'gallery_rank':i['gallery_rank'],'approval_index':i['approval_index'],'internal_id_not_rank':True,'candidate_id':i['candidate_id'],'family':i['family'],'stage':i['stage'],'source_front_sha256':i['assets']['front_nobg.png']['sha256'],'source_types':i['source_types'],'theme':i['theme'],'species':sym(i),'name':p['names'][s],'types':stype,'category':p['category'],'stats':stats,'bst':sum(stats),'icon_palette':iconbank,'route_preference':route,'wild_root':root,'water_habitat':p.get('water',False),'evolution':evo,'moves':level_moves,'height':max(3,5+s*7+(3 if 'DRAGON' in stype else 0)),'weight':50+s*210+(s*100 if p['role']=='tank' else 0)}
 row['native_species_id']=reserve[len(rows)]['id'];row['reclaimed_stock_symbol']=reserve[len(rows)]['symbol']
 corrected={k:{'original_sha256':v['sha256'],'corrected_sha256':v['corrected_sha256']} for k,v in i['assets'].items() if 'corrected_file' in v}
 if corrected:row['alpha_corrections']=corrected
 rows.append(row)
assert len(rows)==N and len({r['name'] for r in oldrows+rows})==C
# Retire only allocated source labels at their exact enum values; old guarded family data are retained.
species_file=R/'include/constants/species.h';newspecies=species_file.read_text()
for row,x in zip(rows,reserve):
 pat=r'(?m)^    SPECIES_'+x['symbol']+r'\s*=\s*'+str(x['id'])+r',.*$'
 assert len(re.findall(pat,newspecies))==1,(x,pat)
 newspecies=re.sub(pat,f'    SPECIES_{row["species"]} = {x["id"]}, // Fire Opal: retired dormant {x["symbol"]}.',newspecies,count=1)
# These two aliases referenced the independently verified dormant west-family slots.
# Remove aliases rather than redirecting stock identity to a new custom species.
for alias,old in (("SHELLOS","SHELLOS_WEST"),("GASTRODON","GASTRODON_WEST")):
 pat=f"    SPECIES_{alias} = SPECIES_{old},"
 assert newspecies.count(pat)==1
 newspecies=newspecies.replace(pat,f"    // Retired dormant {alias.title()} alias; original family available in source history.")
species_file.write_text(newspecies)
nat='\n'.join('    NATIONAL_DEX_'+r['species']+',' for r in rows)
edit('include/constants/pokedex.h','    NATIONAL_DEX_'+oldrows[-1]['species']+',','    NATIONAL_DEX_'+oldrows[-1]['species']+',\n'+nat)
edit('include/constants/pokedex.h','#define NATIONAL_DEX_COUNT NATIONAL_DEX_'+oldrows[-1]['species'],'#define NATIONAL_DEX_COUNT NATIONAL_DEX_'+rows[-1]['species'])
edit('include/config/general.h','#define FIRE_OPAL_ROSTER_COUNT 630',f'#define FIRE_OPAL_ROSTER_COUNT {T}')
edit('include/config/general.h','#define FIRE_OPAL_FAKEMON_COUNT 550',f'#define FIRE_OPAL_FAKEMON_COUNT {C}')
ids='\n'.join('    SPECIES_'+r['species']+',' for r in rows)
edit('src/fire_opal_roster.c','    SPECIES_'+oldrows[-1]['species']+',\n};','    SPECIES_'+oldrows[-1]['species']+',\n'+ids+'\n};')
h='src/data/pokemon/fire_opal_roster_index.h'
edit(h,'    [SPECIES_'+oldrows[-1]['species']+'] = 630,','    [SPECIES_'+oldrows[-1]['species']+'] = 630,\n'+'\n'.join(f'    [SPECIES_{x["species"]}] = {631+j},' for j,x in enumerate(rows)))
edit(h,'    [NATIONAL_DEX_'+oldrows[-1]['species']+'] = 630,','    [NATIONAL_DEX_'+oldrows[-1]['species']+'] = 630,\n'+'\n'.join(f'    [NATIONAL_DEX_{x["species"]}] = {631+j},' for j,x in enumerate(rows)))
edit(h,'    NATIONAL_DEX_'+oldrows[-1]['species']+',\n};','    NATIONAL_DEX_'+oldrows[-1]['species']+',\n'+nat+'\n};')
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
 assert len(r['name'])<=12;cat=r['category'][:12];theme=r['theme'].replace('"','').replace("’","'");theme=re.sub(r'[^ -~]','',theme)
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
# Append only new entries; preserve all initial owner-art objects byte-for-byte.
append('src/data/graphics/fire_opal_fakemon.h','\n'.join(gfx)+'\n')
append('src/data/object_events/fire_opal_fakemon.h','\n'.join(owtabs)+'\n')
append('src/data/pokemon/fire_opal_fakemon_learnsets.h','\n'.join(learn)+'\n')
append('src/data/pokemon/species_info/fire_opal_fakemon.h','\n'.join(line.rstrip() for line in '\n'.join(records).splitlines())+'\n')
# Placement strategy lives in separate audited data function. It preserves
# every prior official/custom placement, uses existing coastal Surf habitats
# and supported native time tables, and only replaces duplicate official land slots.
from place_fakemon_836 import place_approved_roots
placement=place_approved_roots(R,oldrows,rows)
combined=oldrows+rows
assert len(combined)==C and len({x['candidate_id'] for x in combined})==C
prior['count']=C;prior['rows']=combined;prior['reserve_836_mapping']=reserve;prior['approval_836_snapshot_sha256']=m['snapshot_sha256'];prior['approval_836_source_archive_sha256']=m['source_archive_sha256'];prior['approval_836_acquisition']=placement
write('tools/fire_opal/fakemon_registry.json',json.dumps(prior,indent=2)+'\n')
print('Appended',len(rows),'approved native species records;',sum(r['wild_root'] for r in rows),'direct wild roots,',sum(not r['wild_root'] for r in rows),'approved adjacent evolutions.')
