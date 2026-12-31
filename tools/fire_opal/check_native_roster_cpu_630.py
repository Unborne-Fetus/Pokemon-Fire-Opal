"""Execute exact linked native ARM Thumb roster functions; no gameplay/save I/O."""
import struct,pathlib,sys,subprocess,zlib,hashlib,json
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB
from unicorn.arm_const import *
R=pathlib.Path(__file__).resolve().parents[2];b=(R/'Pokemon Fire Opal.gba').read_bytes();B=0x08000000
sym={p[2]:int(p[0],16) for l in subprocess.check_output([sys.argv[1],'-n',str(R/'pokeemerald.elf')],text=True).splitlines() if len(p:=l.split())==3}
arr=struct.unpack_from('<630H',b,sym['sFireOpalRoster']-B);assert arr[71:291]==tuple(range(1573,1793)) and arr[291:293]==(701,556) and arr[293:536]==tuple(range(1794,2037)) and arr[536:539]==(92,93,94) and arr[539:547]==tuple(range(2037,2045)) and arr[547:551]==(192,324,331,332) and arr[551:554]==(2045,2046,1435) and arr[554:]==tuple(x["native_species_id"] for x in json.loads((R/"tools/fire_opal/fakemon_registry.json").read_text())["rows"][474:]);assert 1793 not in arr
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,b);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000);END=B;SP=0x03007f00
# ARM code returns to sentinel END; no dependencies on user saves.
def call(name,arg):
 u.reg_write(UC_ARM_REG_R0,arg);u.reg_write(UC_ARM_REG_SP,SP);u.reg_write(UC_ARM_REG_LR,END|1);u.emu_start(sym[name]|1,END,count=10000);assert u.reg_read(UC_ARM_REG_PC)==END,(name,arg);return u.reg_read(UC_ARM_REG_R0)
nats=[]
for i,sp in enumerate(arr,1):
 assert call('FireOpalRosterSpeciesAt',i)==sp
 n=call('FireOpalRosterNationalAt',i);nats.append(n);assert call('FireOpalRosterIndexFromNational',n)==i and call('FireOpalRosterSpeciesFromNational',n)==sp and call('NationalPokedexNumToSpecies',n)==sp and call('SpeciesToNationalPokedexNum',sp)==n
assert len(set(nats))==630 and nats[71:291]==list(range(1026,1246)) and nats[293:536]==list(range(1246,1489)) and nats[536:539]==[92,93,94] and nats[539:547]==list(range(1489,1497)) and nats[547:551]==[192,324,331,332] and nats[551:554]==[1497,1498,1499] and nats[554:]==list(range(1500,1576))
# Exact actual enum constants for native equivalent forms.
import re
s=(R/'include/constants/species.h').read_text();forms={int(re.search(r'SPECIES_'+name+r'\s*=\s*(\d+),',s)[1]) for name in ('MINIOR_CORE_RED','MAUSHOLD_FOUR')};allowed=set(arr)|forms
for sp in range(2048):assert bool(call('FireOpalRosterContains',sp))==(sp in allowed),(sp,call('FireOpalRosterContains',sp))
assert call('FireOpalRosterContains',1793)==0 and call('FireOpalRosterSpeciesAt',0)==0 and call('FireOpalRosterSpeciesAt',631)==0 and call('FireOpalRosterIndexFromNational',1576)==0
print('PASS actual linked ARM CPU: all 630 roster/National ID roundtrips, 2048 species membership checks, reserved HOF marker excluded, boundary cases.')

# Synthetic save data only; verify official layout unaffected and extension marker
# initializes only on writes to extended IDs, preserving legacy 384 flag slots.
SB2=0x02010000;SB1=0x02018000;FILL=SB2+0x28
import tempfile
cc=pathlib.Path(sys.argv[1]).with_name('arm-none-eabi-gcc')
with tempfile.TemporaryDirectory() as tmp:
 o=pathlib.Path(tmp)/'probe.o'
 subprocess.run([str(cc),'-mthumb','-march=armv4t','-mabi=apcs-gnu','-std=gnu17','-DMODERN=1','-DTESTING=0','-DEMERALD','-iquote',str(R/'include'),'-c',str(R/'tools/fire_opal/save_layout_probe.c'),'-o',str(o)],check=True)
 q=subprocess.check_output([sys.argv[1],'-S',str(o)],text=True)
 offsets={p[3]:int(p[1],16) for l in q.splitlines() if len(p:=l.split())==4}
extraOffset=offsets['offset_extra_retired_dex']-1
assert offsets['size_sb1']==0x3cd0 and offsets['size_sb2']==0xf2c
EXTRA=SB1+extraOffset; u.mem_write(sym['gSaveBlock2Ptr'],struct.pack('<I',SB2));u.mem_write(sym['gSaveBlock1Ptr'],struct.pack('<I',SB1))
def flag(n,op):
 u.reg_write(UC_ARM_REG_R1,op);return call('FireOpalFakemonDexFlag',n)
def load(a,b):
 u.mem_write(SB1,a);u.mem_write(SB2,b)
def raw():return bytes(u.mem_read(SB1,0x3cd0)),bytes(u.mem_read(SB2,0xf2c))
def outside(a,b,offset,length):
 assert a[:offset]==b[:offset] and a[offset+length:]==b[offset+length:]
blank1=b'\xab'*0x3cd0;blank2=b'\xcd'*0xf2c
load(blank1,blank2)
for n in range(1026,1576):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==(blank1,blank2)
for n in (1025,1576):flag(n,3)
assert raw()==(blank1,blank2)
for n in range(1026,1576):
 flag(n,2)
 if n%2:flag(n,3)
a,b=raw();outside(a,blank1,extraOffset,52);outside(b,blank2,0x28,104)
assert a[extraOffset:extraOffset+8]==b'FODEXE\x55\xA7' and b[0x28:0x30]==b'FODEX2\x55\xA7'
for n in range(1026,1576):assert flag(n,0)==1 and flag(n,1)==n%2
load(bytes(0x3cd0),bytes(0xf2c));load(a,b)
for n in range(1026,1576):assert flag(n,0)==1 and flag(n,1)==n%2
call('FireOpalResetFakemonDexFlags',0)
for n in range(1026,1576):assert flag(n,0)==0 and flag(n,1)==0
# Old 393/v2 SaveBlock2 preserves all original flags; SB1 extension uninitialized.
legacy=bytearray(blank2);legacy[0x28:0x28+104]=bytes(104);legacy[0x28:0x30]=b'FODEX2\x55\xA7'
for n in range(320):
 legacy[0x30+n//8]|=1<<(n%8)
 if n%2:legacy[0x30+48+n//8]|=1<<(n%8)
load(blank1,bytes(legacy))
for n in range(1026,1346):assert flag(n,0)==1 and flag(n,1)==(n-1026)%2
for n in range(1346,1576):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==(blank1,bytes(legacy))
flag(1499,3);a,b=raw();assert b==bytes(legacy);outside(a,blank1,extraOffset,52);assert flag(1499,1)==1
for n in range(1026,1346):assert flag(n,0)==1 and flag(n,1)==(n-1026)%2
# Extended first write and old v1 compatibility.
v1=bytearray(blank2);v1[0x28:0x28+104]=bytes(104);v1[0x28:0x30]=b'FODEX1\x55\xA7';v1[0x30]=1;v1[0x30+13]=2;v1[0x30+12]=128;v1[0x30+25]=128;load(blank1,bytes(v1))
assert flag(1026,0)==1 and flag(1027,1)==1 and flag(1129,0)==1 and flag(1129,1)==1 and flag(1499,1)==0;assert raw()==(blank1,bytes(v1))
flag(1499,3);assert flag(1499,1)==1 and flag(1026,0)==1 and flag(1027,1)==1 and flag(1129,0)==1 and flag(1129,1)==1
print('PASS synthetic native flags: 550 custom, 384-SB2 / 166-SB1 split, bounds, legacy v2 read-only+extra first write, v1 migration, cold reload, reset, untouched adjacent bytes; SB1 offset',hex(extraOffset))

# Simulate a prior 539 save whose first 463 custom flags fill both blocks.
load(blank1,blank2)
for n in range(1026,1489):
 flag(n,2)
 if n%2:flag(n,3)
prior1,prior2=raw()
for n in range(1489,1576):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==(prior1,prior2)
flag(1496,3)
for n in range(1026,1489):assert flag(n,0)==1 and flag(n,1)==n%2
assert flag(1496,1)==1
print('PASS exact prior 539 save custom flags retained, 8 new bits initially clear and independent.')

# All original 551 flags are preserved, last 3 new bits independent of numeric species ID.
load(blank1,blank2)
for n in range(1026,1497):
 flag(n,2)
 if n%2:flag(n,3)
prior1,prior2=raw()
for n in range(1497,1500):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==(prior1,prior2)
for n in range(1497,1500):flag(n,3)
for n in range(1026,1497):assert flag(n,0)==1 and flag(n,1)==n%2
for n in range(1497,1500):assert flag(n,1)==1
assert call('IsSpeciesEnabled',1435)==1
assert call('FireOpalRosterContains',1435)==1 and call('FireOpalRosterContains',2047)==0 and call('FireOpalRosterContains',1793)==0
assert call('NationalPokedexNumToSpecies',1499)==1435
assert call('NationalPokedexNumToSpecies',249)==0 # stock Lugia is not active
print('PASS 551 legacy flag positions preserved, Eclipse zero-row allocation now real enabled/routed 1435 -> 1499; egg sentinel2047 and HOF marker excluded.')
# Actual linked catch-only helper; no user saves or gameplay. A non-caught battle
# outcome must not set seen/caught; B_OUTCOME_CAUGHT only.
load(blank1,blank2)
for species,national in ((2045,1497),(2046,1498),(1435,1499)):
 u.mem_write(sym['gSpecialVar_0x8004'],struct.pack('<H',species))
 assert call('FireOpalLegendaryCaught',0)==0
 for outcome in (1,2,4):
  old=raw()
  u.mem_write(sym['gBattleOutcome'],bytes([outcome]))
  call('FireOpalLegendaryRecordCaught',0)
  assert call('FireOpalLegendaryCaught',0)==0 and raw()==old
 u.mem_write(sym['gBattleOutcome'],bytes([7]))
 call('FireOpalLegendaryRecordCaught',0)
 assert call('FireOpalLegendaryCaught',0)==1 and flag(national,1)==1 and flag(national,0)==1
print('PASS actual native catch recording: win/KO, loss, flee never set flag; only caught outcome sets exact Guide, Tester, Eclipse flags.')

load(blank1,blank2)
for n in range(1026,1500):
 flag(n,2)
 if n%2:flag(n,3)
before=raw()
for n in range(1500,1576):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==before
for n in range(1500,1576):flag(n,2);flag(n,3)
for n in range(1026,1500):assert flag(n,0)==1 and flag(n,1)==n%2
for n in range(1500,1576):assert flag(n,0)==1 and flag(n,1)==1
print('PASS exact 554 prior custom flags and 76 new noncontiguous low-ID species independent seen/caught flags; old saves preserved.')

# Exact previous 594 save flags stay independent of 36 appended low native identities.
load(blank1,blank2)
for n in range(1026,1540):
 flag(n,2)
 if n%2:flag(n,3)
before=raw()
for n in range(1540,1576):assert flag(n,0)==0 and flag(n,1)==0
assert raw()==before
for n in range(1540,1576):flag(n,2);flag(n,3)
for n in range(1026,1540):assert flag(n,0)==1 and flag(n,1)==n%2
for n in range(1540,1576):assert flag(n,0)==1 and flag(n,1)==1
print('PASS exact prior 594 save flags preserved and 36 appended custom flags independently assigned.')
