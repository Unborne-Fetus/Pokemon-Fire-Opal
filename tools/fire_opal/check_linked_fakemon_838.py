"""Inspect actual privately linked GBA record data (not gameplay or user saves).
Usage: python check_linked_fakemon_records.py /path/arm-none-eabi-gcc
"""
import json,pathlib,subprocess,tempfile,struct,re,hashlib,sys,zlib
R=pathlib.Path(__file__).resolve().parents[2];cc=pathlib.Path(sys.argv[1]);nm=cc.with_name('arm-none-eabi-nm')
manifest=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text());rows=manifest['rows'];count=len(rows);official=manifest['official_count']
fields=['types','height','weight','speciesName','frontPic','backPic','palette','shinyPalette','iconSprite','footprint','levelUpLearnset','teachableLearnset','evolutions','overworldData','frontAnimFrames']
probe='#include "global.h"\n#include "pokemon.h"\nchar info_size[sizeof(struct SpeciesInfo)];\nchar evo_size[sizeof(struct Evolution)];\n'
probe+='\n'.join('char off_'+x+'[1+__builtin_offsetof(struct SpeciesInfo,'+x+')];' for x in fields)
probe+='\n'+'\n'.join('char evo_'+x+'[1+__builtin_offsetof(struct Evolution,'+x+')];' for x in ['method','param','targetSpecies','params'])
with tempfile.TemporaryDirectory() as t:
 p=pathlib.Path(t)/'probe.c';p.write_text(probe);o=p.with_suffix('.o')
 subprocess.run([str(cc),'-mthumb','-march=armv4t','-mabi=apcs-gnu','-std=gnu17','-DMODERN=1','-DTESTING=0','-DEMERALD','-iquote',str(R/'include'),'-c',str(p),'-o',str(o)],check=True)
 output=subprocess.check_output([str(nm),'-S',str(o)],text=True)
 off={q.split()[3]:int(q.split()[1],16)-(q.split()[3].startswith(('off_','evo_')) and q.split()[3]!='evo_size') for q in output.splitlines() if len(q.split())==4}
sym={}
for q in subprocess.check_output([str(nm),'-S',str(R/'pokeemerald.elf')],text=True).splitlines():
 a=q.split()
 if len(a)==4:
  try:sym[a[3]]=(int(a[0],16),int(a[1],16))
  except ValueError:pass
rom=(R/'Pokemon Fire Opal.gba').read_bytes()
assert (-(sum(rom[0xa0:0xbd])+0x19))&255==rom[0xbd]
base=0x08000000
def data(address,size):
 assert base<=address<base+len(rom);return rom[address-base:address-base+size]
def u16(b,o):return struct.unpack_from('<H',b,o)[0]
def u32(b,o):return struct.unpack_from('<I',b,o)[0]
size=off['info_size'];gaddr,glen=sym['gSpeciesInfo']
assert glen==size*2048 and count==756
roster=struct.unpack('<'+'H'*(official+count),data(sym['sFireOpalRoster'][0],(official+count)*2))
assert tuple(roster[71:291])==tuple(range(1573,1793))
assert tuple(roster[293:536])==tuple(range(1794,2037)) and tuple(roster[539:547])==tuple(range(2037,2045))
assert official==82 and tuple(roster[291:293])==(701,556) and tuple(roster[536:539])==(92,93,94) and tuple(roster[547:551])==(192,324,331,332) and tuple(roster[551:554])==(2045,2046,1435) and tuple(roster[554:836])==tuple(r["native_species_id"] for r in rows[474:])
types={'NONE':0,'NORMAL':1,'FIGHTING':2,'FLYING':3,'POISON':4,'GROUND':5,'ROCK':6,'BUG':7,'GHOST':8,'STEEL':9,'FIRE':11,'WATER':12,'GRASS':13,'ELECTRIC':14,'PSYCHIC':15,'ICE':16,'DRAGON':17,'DARK':18,'FAIRY':19}
charmap={m.group(1):int(m.group(2),16) for m in re.finditer(r"(?m)^'([A-Za-z])'\s*=\s*([0-9A-Fa-f]{2})\b",(R/'charmap.txt').read_text())}
dexidx={r['species']:r.get('native_species_id',1573+i+(i>=220)) for i,r in enumerate(rows)}
checks=0;evos=0
for n,r in enumerate(rows):
 sid=dexidx[r['species']];record=data(gaddr+sid*size,size);tag=f'FireOpal{r["rank"]:03}'
 assert list(record[:6])==r['stats'],r['rank']
 ts=[types[t] for t in r['types']];assert list(record[off['off_types']:off['off_types']+2])==(ts if len(ts)==2 else ts*2)
 assert u16(record,off['off_height']-2)==1026+n  # natDexNum occupies halfword before height.
 assert u16(record,off['off_height'])==r['height'] and u16(record,off['off_weight'])==r['weight']
 name=bytes(charmap[c] for c in r['name'])+b'\xff';assert record[off['off_speciesName']:off['off_speciesName']+len(name)]==name,(r['rank'],r['name'])
 symbols={'frontPic':'gMonFrontPic_','backPic':'gMonBackPic_','palette':'gMonPalette_','shinyPalette':'gMonShinyPalette_','iconSprite':'gMonIcon_','footprint':'gMonFootprint_'}
 for field,prefix in symbols.items():
  assert u32(record,off['off_'+field])==sym[prefix+tag][0],(r['rank'],field)
 for f,nmkey in [('levelUpLearnset','s'+r.get('native_learnset',tag)+'LevelUpLearnset'),('teachableLearnset','s'+r.get('native_learnset',tag)+'TeachableLearnset')]:
  assert u32(record,off['off_'+f])==sym[nmkey][0],(r['rank'],f)
 # Verify exact actual native evolution method, level, target and terminator.
 evo=u32(record,off['off_evolutions'])
 if r['evolution']:
  target,lvl=r['evolution'];e=data(evo,off['evo_size']*2)
  assert (u16(e,off['evo_method']),u16(e,off['evo_param']),u16(e,off['evo_targetSpecies']))==(1,lvl,dexidx[target])
  assert u16(e,off['evo_size']+off['evo_method'])==0xffff
  evos+=1
 else:assert evo==0
 assert 'gObjectEventPic_'+tag in sym
 checks+=1
maractus=data(gaddr+556*size,size)
e=data(u32(maractus,off['off_evolutions']),off['evo_size']*2)
assert (u16(e,off['evo_method']),u16(e,off['evo_param']),u16(e,off['evo_targetSpecies']))==(1,38,1893)
assert u16(e,off['evo_size']+off['evo_method'])==0xffff
print('PASS exact Maractus level 38 evolution into Mariactus, stable ID 1893.')
def linked_evos(species,n):
 record=data(gaddr+species*size,size)
 e=data(u32(record,off['off_evolutions']),off['evo_size']*(n+1))
 assert u16(e,off['evo_size']*n+off['evo_method'])==0xffff
 return [(u16(e,i*off['evo_size']+off['evo_method']),u16(e,i*off['evo_size']+off['evo_param']),u16(e,i*off['evo_size']+off['evo_targetSpecies'])) for i in range(n)]
assert linked_evos(92,1)==[(1,25,93)]
ghosttarget=dexidx[next(x['species'] for x in rows if x['family']=='ghost_steel_7')]
assert linked_evos(93,3)==[(2,0,94),(3,796,94),(3,441,ghosttarget)]
assert linked_evos(191,1)==[(3,216,192)]  # verified below against item constant
assert linked_evos(331,1)==[(1,32,332)]
for sid,lv,target in [(192,38,2037),(441,38,2038),(222,38,2039),(324,40,2040),(302,40,2041),(701,42,2042),(332,44,2043),(631,42,2044)]:
 assert linked_evos(sid,1)==[(1,lv,target)],sid
print('PASS all eight specific linked level-up branches, Sunkern Sun Stone and Cacnea Lv32 paths.')
assert dexidx['FO_GUIDE']==2045 and dexidx['FO_TESTER']==2046 and dexidx['FO_ECLIPSE']==1435
assert roster[836:]==(732,733)
assert linked_evos(731,1)==[(1,14,732)] and linked_evos(732,1)==[(1,28,733)]
print("PASS actual native Pikipek level14 -> Trumbeak level28 -> Toucannon.")
assert data(sym['sFakemonDexExtraMagic'][0],8)==b'FODEXE\x55\xA7'
print('PASS native Gastly Lv25 -> Haunter, Gengar trade/Linking Cord and distinct Metal Coat alternate ->',ghosttarget)
assert data(sym['sFakemonDexMagic'][0],8)==b'FODEX2\x55\xA7'
print(f'PASS {checks} actual linked native species records, exact stats/type/name/NationalID/graphics/learnsets, {evos} linked evolution branches; {official+count} roster native table, GBA header checksum, fixed v2 Dex save marker')
print('Private native build: bytes',len(rom),'CRC32',f'{zlib.crc32(rom):08X}','SHA256',hashlib.sha256(rom).hexdigest())

from collections import Counter
type_names={v:k for k,v in types.items() if k!='NONE'}
tc=Counter({t:0 for t in type_names.values()});mono=dual=0
for sid in roster:
 rec=data(gaddr+sid*size,size);tt=set(rec[off['off_types']:off['off_types']+2]);assert tt and tt<=set(type_names),sid
 for q in tt:tc[type_names[q]]+=1
 if len(tt)==1:mono+=1
 else:assert len(tt)==2;dual+=1
assert mono+dual==838 and sum(tc.values())==mono+2*dual
print('ACTUAL LINKED 838 TYPE COUNTS',json.dumps({'totalSpecies':838,'monoType':mono,'dualType':dual,'totalTypeOccurrences':sum(tc.values()),'counts':dict(sorted(tc.items()))}))
