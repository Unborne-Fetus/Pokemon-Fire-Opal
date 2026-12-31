"""Actual native ARM Thumb SaveBlock flash serialization and reload compatibility proof.
Only synthetic data; hooks replace flash device and unrelated party/object transfer.
"""
import collections,hashlib,json,pathlib,struct,subprocess,sys,zlib
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_HOOK_CODE
from unicorn.arm_const import *
B=0x08000000; END=B; SP=0x03007e00; SS=4096; SD=3968
MASK32=0xffffffff
class Machine:
 def __init__(self,rom,elf,nm,flash=None):
  self.raw=pathlib.Path(rom).read_bytes()
  self.syms={}
  for l in subprocess.check_output([nm,'-n',elf],text=True).splitlines():
   p=l.split()
   if len(p)==3:
    try:self.syms[p[2]]=int(p[0],16)
    except ValueError:pass
  u=self.u=Uc(UC_ARCH_ARM,UC_MODE_THUMB)
  u.mem_map(B,0x2000000);u.mem_write(B,self.raw)
  u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000)
  self.flash=list(flash or [bytes(SS)]*32);self.writes=[];self.reads=[]
  self.sb1=self.addr('gSaveblock1');self.sb2=self.addr('gSaveblock2');self.storage=self.addr('gPokemonStorage')
  self.layout=[struct.unpack_from('<HH',self.raw,self.addr('sSaveSlotLayout')-B+4*i) for i in range(14)]
  self.s1size=sum(x[1] for x in self.layout[1:5]);self.s2size=self.layout[0][1];self.stsize=sum(x[1] for x in self.layout[5:14])
  for ptr,value in [('gSaveBlock1Ptr',self.sb1),('gSaveBlock2Ptr',self.sb2),('gPokemonStoragePtr',self.storage),('gFlashMemoryPresent',1)]:
   u.mem_write(self.addr(ptr),struct.pack('<I',value))
  for sym in ('ProgramFlashSectorAndVerify','ReadFlash','CopyPartyAndObjectsToSave','CopyPartyAndObjectsFromSave'):
   x=self.addr(sym)&~1
   u.hook_add(UC_HOOK_CODE,self.hook,begin=x,end=x,user_data=sym)
 def addr(self,n):return self.syms[n]
 def hook(self,u,addr,size,sym):
  a,b,c,d=[u.reg_read(r) for r in (UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3)]
  if sym=='ProgramFlashSectorAndVerify':
   assert a<32
   self.flash[a]=bytes(u.mem_read(b,SS));self.writes.append(a)
  elif sym=='ReadFlash':
   assert a<32 and b+d<=SS,(a,b,c,d)
   u.mem_write(c,self.flash[a][b:b+d]);self.reads.append(a)
  # Party/object transfer is intentionally stubbed (doesn't participate in flash checksum).
  u.reg_write(UC_ARM_REG_R0,0);u.reg_write(UC_ARM_REG_PC,u.reg_read(UC_ARM_REG_LR))
 def call(self,n,a=0,b=0):
  self.u.reg_write(UC_ARM_REG_R0,a);self.u.reg_write(UC_ARM_REG_R1,b);self.u.reg_write(UC_ARM_REG_SP,SP);self.u.reg_write(UC_ARM_REG_LR,END|1)
  self.u.emu_start(self.addr(n)|1,END,count=30000000)
  assert self.u.reg_read(UC_ARM_REG_PC)==END,(n,hex(self.u.reg_read(UC_ARM_REG_PC)))
  return self.u.reg_read(UC_ARM_REG_R0)
 def set_data(self,a,b,c):
  assert len(a)==self.s1size and len(b)==self.s2size and len(c)==self.stsize
  self.u.mem_write(self.sb1,a);self.u.mem_write(self.sb2,b);self.u.mem_write(self.storage,c)
 def data(self):return tuple(bytes(self.u.mem_read(a,n)) for a,n in [(self.sb1,self.s1size),(self.sb2,self.s2size),(self.storage,self.stsize)])
 def flag(self,n,op):return self.call('FireOpalFakemonDexFlag',n,op)
 def save(self):
  self.writes.clear();assert self.call('HandleSavingData',0)==0
  assert len(self.writes)==14 and len(set(self.writes))==14
  return self.flash
 def load(self):
  self.reads.clear();assert self.call('LoadGameSave',0)==1
  assert len(self.reads)>=42
  return self.data()
def checksum(data):
 x=sum(struct.unpack('<'+'I'*(len(data)//4),data[:len(data)//4*4]))&MASK32
 return ((x>>16)+x)&0xffff
def get_sector(m,sid):
 hits=[s for s in m.flash if struct.unpack_from('<HHII',s,0xff4)[0]==sid and struct.unpack_from('<HHII',s,0xff4)[2]==0x08012025]
 assert hits
 return max(hits,key=lambda s:struct.unpack_from('<I',s,0xffc)[0])
def pattern(n,seed):return bytes((i*17+seed+(i//7)*3)%256 for i in range(n))

nm,oldrom,oldelf=sys.argv[1:4]
old=Machine(oldrom,oldelf,nm); assert old.s1size==0x3cd0 and old.s2size==0xf2c
old.set_data(pattern(old.s1size,3),pattern(old.s2size,7),pattern(old.stsize,11))
old.call('FireOpalResetFakemonDexFlags')
for n in range(1026,1576):
 if n%3:old.flag(n,2)
 if n%5==0:old.flag(n,3)
prior=old.data()
old.save()
last=get_sector(old,4);prev_len=old.layout[4][1];assert prev_len==3664
assert last[prev_len:SD]==bytes(SD-prev_len)
stored=struct.unpack_from('<H',last,0xff6)[0];assert stored==checksum(last[:prev_len])==checksum(last[:prev_len+72])
cold=Machine(oldrom,oldelf,nm,old.flash);assert cold.load()==prior
for n in range(1026,1576):assert cold.flag(n,0)==bool(n%3) and cold.flag(n,1)==(n%5==0)
print('PASS real 630 native sector write, checksum, cold LoadGameSave, exact old 550 flag roundtrip; unused legacy final-sector padding is zero, extended 72-byte checksum identical.')
if len(sys.argv)==4:sys.exit()
newrom,newelf=sys.argv[4:6];new=Machine(newrom,newelf,nm,old.flash)
assert new.s1size==0x3d18 and new.s2size==old.s2size and new.stsize==old.stsize
assert len(new.layout)==14 and all(a==b for i,(a,b) in enumerate(zip(old.layout,new.layout)) if i!=4)
assert new.layout[4]==(old.layout[4][0],old.layout[4][1]+72)
loaded=new.load()
assert loaded==(prior[0]+bytes(72),prior[1],prior[2])
for n in range(1026,1576):assert new.flag(n,0)==bool(n%3) and new.flag(n,1)==(n%5==0)
for n in range(1576,1782):assert new.flag(n,0)==0 and new.flag(n,1)==0
assert new.data()==loaded # reads cannot mutate legacy save
# Add 206 new IDs, including ten remaining slots in previous retired SB1 region
for n in range(1576,1782):
 if n%2:new.flag(n,2)
 if n%7==0:new.flag(n,3)
for n in range(1026,1576):assert new.flag(n,0)==bool(n%3) and new.flag(n,1)==(n%5==0)
for n in range(1576,1782):assert new.flag(n,0)==bool(n%2) and new.flag(n,1)==(n%7==0)
expanded=new.data()
assert expanded[0][0x3cd0:0x3cd8]==b'FODEXT\x55\xA7'
assert expanded[0][:0x988]==prior[0][:0x988] and expanded[0][0x988+52:0x3cd0]==prior[0][0x988+52:] and expanded[1:]==prior[1:]
# New bounds and invalid reads/writes cannot alias any permitted custom ID.
for n in (1025,1782,1842,65535):
 for op in range(4):assert new.flag(n,op)==0
assert new.data()==expanded
new.save()
sec=get_sector(new,4)
assert struct.unpack_from('<H',sec,0xff6)[0]==checksum(sec[:new.layout[4][1]])
assert sec[new.layout[4][1]:SD]==bytes(SD-new.layout[4][1])
fresh=Machine(newrom,newelf,nm,new.flash)
assert fresh.load()==expanded
for n in range(1026,1576):assert fresh.flag(n,0)==bool(n%3) and fresh.flag(n,1)==(n%5==0)
for n in range(1576,1782):assert fresh.flag(n,0)==bool(n%2) and fresh.flag(n,1)==(n%7==0)
fresh.call('FireOpalResetFakemonDexFlags')
for n in range(1026,1782):assert fresh.flag(n,0)==0 and fresh.flag(n,1)==0
print('PASS exact native legacy save accepted by final 838, all 550 old flags and 206 new flags cold reloaded, 14-sector save rewrite checksum, inactive bounds, reset, no adjacent-byte changes.')
print(json.dumps({'oldCRC':f'{zlib.crc32(old.raw):08X}','newCRC':f'{zlib.crc32(new.raw):08X}','prior550Preserved':True,'new206Independent':True,'oldNativeWrite':True,'newNativeReadRewriteColdReload':True,'oldSectorSize':prev_len,'newSectorSize':new.layout[4][1],'trailingBytesZero':True,'hookedHardwareOnly':['ReadFlash','ProgramFlashSectorAndVerify','CopyPartyAndObjectsToSave','CopyPartyAndObjectsFromSave']},indent=2))
