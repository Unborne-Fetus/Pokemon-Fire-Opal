"""Execute exact linked native ARM Thumb roster functions; no gameplay/save I/O."""
import struct,pathlib,sys,subprocess,zlib,hashlib,json
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB
from unicorn.arm_const import *
R=pathlib.Path(__file__).resolve().parents[2];b=(R/'Pokemon Fire Opal.gba').read_bytes();assert zlib.crc32(b)==0xefb70e10 and hashlib.sha256(b).hexdigest()=='2734f01eb7efac8e6131485a2e154d04a9cb2e7695a08f753679c2afa4d6affe';B=0x08000000
sym={p[2]:int(p[0],16) for l in subprocess.check_output([sys.argv[1],'-n',str(R/'pokeemerald.elf')],text=True).splitlines() if len(p:=l.split())==3}
arr=struct.unpack_from('<346H',b,sym['sFireOpalRoster']-B);assert arr[71:291]==tuple(range(1573,1793)) and arr[291:293]==(701,556) and arr[293:]==tuple(range(1794,1847));assert 1793 not in arr
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,b);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000);END=B;SP=0x03007f00
# ARM code returns to sentinel END; no dependencies on user saves.
def call(name,arg):
 u.reg_write(UC_ARM_REG_R0,arg);u.reg_write(UC_ARM_REG_SP,SP);u.reg_write(UC_ARM_REG_LR,END|1);u.emu_start(sym[name]|1,END,count=10000);assert u.reg_read(UC_ARM_REG_PC)==END,(name,arg);return u.reg_read(UC_ARM_REG_R0)
nats=[]
for i,sp in enumerate(arr,1):
 assert call('FireOpalRosterSpeciesAt',i)==sp
 n=call('FireOpalRosterNationalAt',i);nats.append(n);assert call('FireOpalRosterIndexFromNational',n)==i and call('FireOpalRosterSpeciesFromNational',n)==sp
assert len(set(nats))==346 and nats[71:291]==list(range(1026,1246)) and nats[293:]==list(range(1246,1299))
# Exact actual enum constants for native equivalent forms.
import re
s=(R/'include/constants/species.h').read_text();forms={int(re.search(r'SPECIES_'+name+r'\s*=\s*(\d+),',s)[1]) for name in ('MINIOR_CORE_RED','MAUSHOLD_FOUR')};allowed=set(arr)|forms
for sp in range(1847):assert bool(call('FireOpalRosterContains',sp))==(sp in allowed),(sp,call('FireOpalRosterContains',sp))
assert call('FireOpalRosterContains',1793)==0 and call('FireOpalRosterSpeciesAt',0)==0 and call('FireOpalRosterSpeciesAt',347)==0 and call('FireOpalRosterIndexFromNational',1299)==0
print('PASS actual linked ARM CPU: all 346 roster/National ID roundtrips, 1847 species membership checks, reserved HOF marker excluded, boundary cases.')
# Exact native custom flag routine; only synthetic RAM. ARM save-layout probe
# verified SB2 Pokedex offset 0x18, filler offset 0x10, 104 byte capacity.
SAVE=0x02010000;FILL=SAVE+0x28;u.mem_write(sym['gSaveBlock2Ptr'],struct.pack('<I',SAVE));u.mem_write(SAVE,b'\xab'*0xf2c)
def flag(n,op):
 u.reg_write(UC_ARM_REG_R1,op);return call('FireOpalFakemonDexFlag',n)
for n in range(1026,1299):assert flag(n,0)==0 and flag(n,1)==0
assert u.mem_read(SAVE,0xf2c)==b'\xab'*0xf2c
for n in (1025,1299):flag(n,3)
assert u.mem_read(SAVE,0xf2c)==b'\xab'*0xf2c
for n in range(1026,1299):
 flag(n,2)
 if n%2:flag(n,3)
assert u.mem_read(FILL,8)==b'FODEX2\x55\xA7';assert u.mem_read(SAVE,0x28)==b'\xab'*0x28;assert u.mem_read(FILL+104,0xf2c-0x28-104)==b'\xab'*(0xf2c-0x28-104)
for n in range(1026,1299):assert flag(n,0)==1 and flag(n,1)==n%2
raw=bytes(u.mem_read(SAVE,0xf2c));u.mem_write(SAVE,bytes(0xf2c));u.mem_write(SAVE,raw)
for n in range(1026,1299):assert flag(n,0)==1 and flag(n,1)==n%2
call('FireOpalResetFakemonDexFlags',0)
for n in range(1026,1299):assert flag(n,0)==0 and flag(n,1)==0
# Exact v1 read stays read-only, first new write preserves previous bits.
raw=bytearray(b'\xab'*0xf2c);raw[0x28:0x28+104]=bytes(104);raw[0x28:0x28+8]=b'FODEX1\x55\xA7';raw[0x28+8]=1;raw[0x28+21]=2;raw[0x28+20]=128;raw[0x28+33]=128;u.mem_write(SAVE,bytes(raw));assert flag(1026,0)==1 and flag(1027,1)==1 and flag(1129,0)==1 and flag(1129,1)==1 and flag(1298,1)==0;assert u.mem_read(SAVE,0xf2c)==bytes(raw)
flag(1298,3);assert flag(1298,1)==1 and flag(1026,0)==1 and flag(1027,1)==1 and flag(1129,0)==1 and flag(1129,1)==1 and u.mem_read(FILL,8)==b'FODEX2\x55\xA7'
print('PASS actual linked ARM CPU: all 273 custom bits, undefined marker reads, invalid boundaries, fixed offsets/adjacent bytes, cold-copy reload, reset and v1→v2 first-write migration (synthetic RAM only).')
