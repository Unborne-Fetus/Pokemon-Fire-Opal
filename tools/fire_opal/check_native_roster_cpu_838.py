"""Actual final linked CPU roster verification, independently compare old 630 IDs and all 838."""
import struct,pathlib,sys,subprocess,json,re
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB
from unicorn.arm_const import *
R=pathlib.Path(__file__).resolve().parents[2]
rom=R/'Pokemon Fire Opal.gba';b=rom.read_bytes();B=0x08000000
nm,oldrom,oldelf=sys.argv[1:]
def symbols(elf):
 out={}
 for l in subprocess.check_output([nm,'-n',str(elf)],text=True).splitlines():
  p=l.split()
  if len(p)==3:
   try:out[p[2]]=int(p[0],16)
   except ValueError:pass
 return out
sym=symbols(R/'pokeemerald.elf');oldsyms=symbols(oldelf)
old=pathlib.Path(oldrom).read_bytes();prior=struct.unpack_from('<630H',old,oldsyms['sFireOpalRoster']-B)
arr=struct.unpack_from('<838H',b,sym['sFireOpalRoster']-B)
reg=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text());assert len(reg['rows'])==756 and reg['official_count']==82
assert arr[:630]==prior and arr[630:836]==tuple(r['native_species_id'] for r in reg['rows'][550:])
assert arr[836:]==(732,733)
assert len(set(arr))==838 and 1793 not in arr and 2047 not in arr
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,b);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000)
END=B;SP=0x03007e00;checks=0
def call(n,a=0,c=0):
 global checks
 u.reg_write(UC_ARM_REG_R0,a);u.reg_write(UC_ARM_REG_R1,c);u.reg_write(UC_ARM_REG_SP,SP);u.reg_write(UC_ARM_REG_LR,END|1)
 u.emu_start(sym[n]|1,END,count=20000);assert u.reg_read(UC_ARM_REG_PC)==END,(n,a,c);checks+=1
 return u.reg_read(UC_ARM_REG_R0)
nationals=[]
for i,sp in enumerate(arr,1):
 assert call('FireOpalRosterSpeciesAt',i)==sp
 n=call('FireOpalRosterNationalAt',i);nationals.append(n)
 assert call('FireOpalRosterSpeciesFromNational',n)==sp
 assert call('FireOpalRosterIndexFromNational',n)==i
 assert call('NationalPokedexNumToSpecies',n)==sp
 assert call('SpeciesToNationalPokedexNum',sp)==n
assert len(set(nationals))==838
assert nationals[630:836]==list(range(1576,1782))
oldn=struct.unpack_from('<630I',old,oldsyms['sFireOpalRosterNationals']-B)
assert tuple(nationals[:630])==oldn
s=(R/'include/constants/species.h').read_text()
forms={int(re.search(r'SPECIES_'+name+r'\s*=\s*(\d+),',s)[1]) for name in ('MINIOR_CORE_RED','MAUSHOLD_FOUR')}
active=set(arr)|forms
for sp in range(2048):
 assert bool(call('FireOpalRosterContains',sp))==(sp in active)
 assert bool(call('IsSpeciesEnabled',sp))==(sp in active or sp==2047)
for n in [0,839,65535]:assert call('FireOpalRosterSpeciesAt',n)==0
for n in [0,1782,65535]:assert call('FireOpalRosterIndexFromNational',n)==0
print(f'PASS {checks} actual linked native checks; all 838 roster/National roundtrips, exact 630 prior species and Nationals, 206 appended, full 2048 membership/enable guards and boundaries.')
