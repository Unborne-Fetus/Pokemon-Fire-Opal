"""Independent linked ARM Thumb roster and capture identity tests; no gameplay or user-save I/O."""
from pathlib import Path
import sys,struct,subprocess,json,hashlib,zlib
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_HOOK_CODE
from unicorn.arm_const import *
r=Path(sys.argv[1]); nm=sys.argv[2]; b=(r/'Pokemon Fire Opal.gba').read_bytes(); B=0x08000000
syms={}
for l in subprocess.check_output([nm,'-S',str(r/'pokeemerald.elf')],text=True).splitlines():
 p=l.split()
 if len(p)==4:
  try:syms[p[3]]=(int(p[0],16),int(p[1],16))
  except ValueError:pass
def addr(n):return syms[n][0]
arr=struct.unpack_from('<838H',b,addr('sFireOpalRoster')-B)
active=set(arr)|{1199,1310}
assert len(active)==840 and arr[551:554]==(2045,2046,1435)
g,size=syms['gSpeciesInfo']; assert size%2048==0; stride=size//2048
assert stride==264
def data(s): return b[g-B+stride*s] != 0
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,b);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000)
END=B;SP=0x03007f00;checks=0
def call(n,a=0,c=0,d=0,e=0):
 global checks
 for reg,val in zip((UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3),(a,c,d,e)):u.reg_write(reg,val)
 u.reg_write(UC_ARM_REG_SP,SP);u.reg_write(UC_ARM_REG_LR,END|1)
 u.emu_start(addr(n)|1,END,count=20000)
 assert u.reg_read(UC_ARM_REG_PC)==END,(n,a,c,hex(u.reg_read(UC_ARM_REG_PC)))
 checks+=1
 return u.reg_read(UC_ARM_REG_R0)
for s in range(2048):
 assert bool(call('FireOpalRosterContains',s))==(s in active),s
 assert bool(call('IsSpeciesEnabled',s))==(s==2047 or s in active),s
 assert bool(call('FireOpalRosterAllowsCapture',s,0))==(s in active),s
 if s==0 or data(s) or s==2047:
  assert call('SanitizeSpeciesId',s)==s,s
for s in (2048,4095,65535):
 assert call('IsSpeciesEnabled',s)==0
 assert call('FireOpalRosterContains',s)==0
for s in range(2048):
 assert call('FireOpalRosterAllowsCapture',s,845)==1
 assert call('FireOpalRosterAllowsCapture',s,25)==0
assert call('FireOpalRosterAllowsCapture',1211,845)==1
assert call('FireOpalRosterAllowsCapture',1212,845)==1
assert call('FireOpalRosterAllowsCapture',1211,0)==0
assert call('FireOpalRosterAllowsCapture',1435,0)==1
assert call('IsSpeciesEnabled',25)==0 and call('SanitizeSpeciesId',25)==25
assert call('IsSpeciesEnabled',417)==1 and call('SanitizeSpeciesId',417)==417
# Direct scripted award guards return before touching player data or creating a monster.
remaining=json.loads(Path(sys.argv[3]).read_text())["unallocated"];remaining=[x["id"] for x in remaining];assert len(remaining)==0
for sp in (25,*remaining,1793,2047,65535):
 assert call('ScriptGiveEgg',sp)==2,sp
 assert call('ScriptGiveMon',sp,5,0)==2,sp
# Direct caught/award functions read only MON_DATA_SPECIES before rejection. Stub this one external getter.
fake_mon=0x0203d000
species_value=25
def hook(uc,address,size,data_):
 if address==(addr('GetBoxMonData3')&~1):
  uc.reg_write(UC_ARM_REG_R0,species_value)
  uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR))
h=u.hook_add(UC_HOOK_CODE,hook,begin=addr('GetBoxMonData3')&~1,end=addr('GetBoxMonData3')&~1)
for sp in (25,*remaining,1793,2047):
 species_value=sp
 assert call('GiveScriptedMonToPlayer',fake_mon,6)==2,sp
 assert call('GiveCapturedMonToPlayer',fake_mon)==2,sp
u.hook_del(h)
proof={'checks':checks,'nativeCrc32':f'{zlib.crc32(b)&0xffffffff:08X}','nativeSha256':hashlib.sha256(b).hexdigest(),'activeRoster':838,'approvedEquivalentForms':2,'activePlusEgg':841,'currentOriginalCaptureGateCases':4097,'directInactiveAwardBlocks':2*(len(remaining)+4)+2*(len(remaining)+3),'stockDisplayRetained':[25],'reservedHofMarkerExcluded':1793}
print(json.dumps(proof,indent=2))
