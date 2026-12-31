"""Run linked Fire Opal Shadow entry, palette and cry regressions, no gameplay.

From project root: python tools/fire_opal/check_shadow_native.py ARM_GCC BASELINE_ELF BASELINE_GBA
Requires Python Unicorn, the linked project GBA/ELF, and a private pre-change build.
"""
from pathlib import Path
import hashlib,json,re,struct,subprocess,sys,tempfile,zlib
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_HOOK_CODE
from unicorn.arm_const import *
R=Path.cwd();CC=Path(sys.argv[1]);NM=CC.with_name('arm-none-eabi-nm');OC=CC.with_name('arm-none-eabi-objcopy')
B=0x08000000; rom=(R/'Pokemon Fire Opal.gba').read_bytes(); old=Path(sys.argv[3]).read_bytes()
vals='ABILITY_SHADOW ABILITY_SHADOW_RAGE ABILITY_NONE ABILITY_WATER_ABSORB SPECIES_MARACTUS SPECIES_NONE STAT_ATK STAT_DEF STAT_SPEED STAT_SPATK STAT_SPDEF DEFAULT_STAT_STAGE MAX_STAT_STAGE MIN_STAT_STAGE BATTLE_TYPE_TRAINER BATTLE_TYPE_DOUBLE BATTLE_TYPE_LINK BATTLE_TYPE_SAFARI B_TRAINER_PLAYER B_TRAINER_OPPONENT_A B_TRAINER_OPPONENT_B PARTY_SIZE CRY_MODE_NORMAL CRY_MODE_FAINT CRY_MODE_DOUBLES BATTLE_CRY_NORMAL BATTLE_CRY_RELEASE_DOUBLE MAX_BATTLERS_COUNT MON_DATA_IS_EGG MON_DATA_IS_SHINY MON_DATA_SPECIES MON_DATA_PERSONALITY'.split()
fields={'SpeciesInfo':['abilities'],'BattlePokemon':['species','ability','statStages','hp','maxHP'],'BattleStruct':['battlerState','eventState','switchInBattlerCounter'],'Task':['data','func','isActive'],'BattleSpriteData':['battlerData'],'BattleSpriteInfo':['transformSpecies'],'MonSpritesGfx':['spritesGfx']}
src='#include "global.h"\n#include "battle.h"\n#include "battle_switch_in.h"\n#include "battle_setup.h"\n#include "sound.h"\n#include "task.h"\n#include "constants/abilities.h"\n#include "constants/species.h"\n'
for c in vals:src+=f'char val_{c}[1+{c}];\n'
for s,ls in fields.items():
 src+=f'char sz_{s}[1+sizeof(struct {s})];\n'
 for f in ls:src+=f'char off_{s}_{f}[1+offsetof(struct {s},{f})];\n'
src+='char sz_Pokemon[1+sizeof(struct Pokemon)];\nchar sz_ability[1+sizeof(enum Ability)];\nchar sz_battler[1+sizeof(enum BattlerId)];\n'
src+='__attribute__((section(".shadowfixture"),used)) const struct BattleStruct fixture = {.battlerState={[1]={.switchIn=1}, [3]={.switchIn=1}},.eventState={.switchIn=SWITCH_IN_EVENTS_FIRST_BLOCK,.battlerSwitchIn=FIRST_EVENT_BLOCK_GENERAL_ABILITIES}};\n'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'probe.c';p.write_text(src);o=p.with_suffix('.o');raw=p.with_suffix('.bin')
 subprocess.run([str(CC),'-mthumb','-march=armv4t','-mabi=apcs-gnu','-std=gnu17','-DMODERN=1','-DTESTING=0','-DEMERALD','-iquote',str(R/'include'),'-c',str(p),'-o',str(o)],check=True)
 off={a[3]:int(a[1],16)-1 for l in subprocess.check_output([str(NM),'-S',str(o)],text=True).splitlines() if len(a:=l.split())==4}
 subprocess.run([str(OC),'-O','binary','--only-section=.shadowfixture',str(o),str(raw)],check=True); fixture=raw.read_bytes()
def v(s):return off['val_'+s]
def f(s,k):return off['off_'+s+'_'+k]
def syms(elf):return {a[2]:int(a[0],16) for l in subprocess.check_output([str(NM),'-n',str(elf)],text=True).splitlines() if len(a:=l.split())==3 and re.fullmatch('[0-9a-fA-F]+',a[0])}
sy=syms(R/'pokeemerald.elf'); osy=syms(sys.argv[2])
def readarr(b,sym,name,n):return struct.unpack_from('<'+'H'*n,b,sym[name]-B)
roster=readarr(rom,sy,'sFireOpalRoster',838);assert roster==readarr(old,osy,'sFireOpalRoster',838) and len(set(roster))==838
# No enabled or disabled species gets the marker, ABI/slots remain unchanged.
for sp in range(2048):
 def triple(blob,symbol):
  a=symbol['gSpeciesInfo']-B+off['sz_SpeciesInfo']*sp+f('SpeciesInfo','abilities')
  return tuple(int.from_bytes(blob[a+i*off['sz_ability']:a+(i+1)*off['sz_ability']],'little') for i in range(3))
 before=triple(old,osy);after=triple(rom,sy)
 assert before==after and v('ABILITY_SHADOW') not in after,(sp,before,after)
assert v('ABILITY_SHADOW')==v('ABILITY_SHADOW_RAGE')+1
print('PASS exact all 838 roster indices, all 2048 species ability triples, append-only marker ID:',v('ABILITY_SHADOW'))
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,rom)
u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000);u.mem_map(0x06000000,0x200000)
def put(a,x,n=1):u.mem_write(a,int(x).to_bytes(n,'little',signed=x<0))
def get(a,n=1,signed=False):return int.from_bytes(u.mem_read(a,n),'little',signed=signed)
def g(k,x,n=1):put(sy[k],x,n)
def arg(i):return u.reg_read([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3][i])
def call(k,*args):
 for i,a in enumerate(args[:4]):u.reg_write([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3][i],a)
 for i,a in enumerate(args[4:]):put(0x03007e00+4*i,a,4)
 u.reg_write(UC_ARM_REG_SP,0x03007e00);u.reg_write(UC_ARM_REG_LR,B|1);u.emu_start(sy[k]|1,B,count=1000000)
 assert u.reg_read(UC_ARM_REG_PC)==B,(k,hex(u.reg_read(UC_ARM_REG_PC)))
 return u.reg_read(UC_ARM_REG_R0)
hooks={}
def stub(k,fun,optional=False):
 if k in sy:hooks[sy[k]&~1]=fun
 else:assert optional,k
def hook(uc,a,size,data):
 if a in hooks:
  uc.reg_write(UC_ARM_REG_R0,hooks[a]()&0xffffffff)
  uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR))
u.hook_add(UC_HOOK_CODE,hook)
bs=0x06010000; g('gBattleStruct',bs,4);u.mem_write(bs,fixture)
g('gBattleTypeFlags',v('BATTLE_TYPE_TRAINER')|v('BATTLE_TYPE_DOUBLE'),4);g('gBattlersCount',4)
u.mem_write(sy['gBattlerPositions'],bytes(range(4)));u.mem_write(sy['gBattlerPartyIndexes'],struct.pack('<4H',0,2,1,3))
def mon(i,k,x=None,n=1):
 a=sy['gBattleMons']+i*off['sz_BattlePokemon']+f('BattlePokemon',k)
 if x is not None:put(a,x,n)
 else:return get(a,n)
def stages(i,values=None):
 a=sy['gBattleMons']+i*off['sz_BattlePokemon']+f('BattlePokemon','statStages')
 if values is not None:u.mem_write(a,bytes(values))
 else:return list(u.mem_read(a,8))
for i in range(4):
 mon(i,'species',v('SPECIES_MARACTUS'),2);mon(i,'ability',v('ABILITY_WATER_ABSORB'),off['sz_ability']);mon(i,'hp',200,2);mon(i,'maxHP',200,2);stages(i,[6]*8)
party=lambda i:sy['gParties']+i*v('PARTY_SIZE')*off['sz_Pokemon']
A=party(v('B_TRAINER_OPPONENT_A')); P=party(v('B_TRAINER_PLAYER')); C=party(v('B_TRAINER_OPPONENT_B'))
# Real metadata ingress, exact selected party slots; a player can never be marked.
call('FireOpalShadowBeginTrainerSetup')
call('FireOpalShadowTrackTrainerMon',P,0,v('ABILITY_SHADOW'))
call('FireOpalShadowTrackTrainerMon',A,2,v('ABILITY_SHADOW'))
call('FireOpalShadowTrackTrainerMon',A,3,v('ABILITY_NONE'))
call('FireOpalShadowTrackTrainerMon',C,3,v('ABILITY_SHADOW'))
call('FireOpalShadowEndTrainerSetup')
call('FireOpalShadowTrackTrainerMon',A,3,v('ABILITY_SHADOW')) # closed window
assert [call('FireOpalShadowIsBattler',i) for i in range(5)]==[0,1,0,0,0]
# Actual switch-in entry point, stop only at the battle script/audio/UI boundary.
stub('GetBattlerAbility',lambda:v('ABILITY_WATER_ABSORB'))
stub('GetBattlerAbilityInternal',lambda:v('ABILITY_WATER_ABSORB'))
stub('GetBattlerHoldEffect',lambda:0)
stub('GetBattlerHoldEffectInternal',lambda:0)
script=[]
stub('BattleScriptCall',lambda:(script.append(arg(0)) or 0))
for i,order in enumerate((1,0,2,3)):put(sy['gBattlersBySpeed']+i*off['sz_battler'],order,off['sz_battler'])
assert call('DoSwitchInEvents')==1
assert script and (script[-1]&~1)==(sy['BattleScript_ShadowAwakens']&~1),script
expected=[6]*8
for k in ('STAT_ATK','STAT_SPATK','STAT_SPEED'):expected[v(k)]=8
for k in ('STAT_DEF','STAT_SPDEF'):expected[v(k)]=4
assert stages(1)==expected and all(stages(i)==[6]*8 for i in (0,2,3)),stages(1)
assert mon(1,'ability',n=off['sz_ability'])==v('ABILITY_WATER_ABSORB')
assert call('FireOpalShadowTryEntry',1)==0 and stages(1)==expected
# Re-entry, stat caps/floors and exact unmarked slot rejection.
u.mem_write(bs,fixture); high=[6]*8
for k in ('STAT_ATK','STAT_SPATK','STAT_SPEED'):high[v(k)]=11
for k in ('STAT_DEF','STAT_SPDEF'):high[v(k)]=1
stages(1,high); assert call('FireOpalShadowTryEntry',1)==1
for k in ('STAT_ATK','STAT_SPATK','STAT_SPEED'):assert stages(1)[v(k)]==12
for k in ('STAT_DEF','STAT_SPDEF'):assert stages(1)[v(k)]==0
assert call('FireOpalShadowTryEntry',3)==0
put(sy['gBattlerPartyIndexes']+2,3,2);assert call('FireOpalShadowIsBattler',1)==0
put(sy['gBattlerPartyIndexes']+2,2,2);assert call('FireOpalShadowIsBattler',1)==1
for bad in (0,v('BATTLE_TYPE_SAFARI'),v('BATTLE_TYPE_TRAINER')|v('BATTLE_TYPE_LINK'),v('BATTLE_TYPE_TRAINER')|(1<<24),v('BATTLE_TYPE_TRAINER')|(1<<26)):
 g('gBattleTypeFlags',bad,4);assert call('FireOpalShadowIsBattler',1)==0
g('gBattleTypeFlags',v('BATTLE_TYPE_TRAINER')|v('BATTLE_TYPE_DOUBLE')|(1<<15),4)
assert call('FireOpalShadowIsBattler',3)==1 # distinct opponent B, not same species-global
g('gBattleTypeFlags',v('BATTLE_TYPE_TRAINER')|v('BATTLE_TYPE_DOUBLE'),4)
print('PASS actual switch-in script and stages; one trigger per entry, ordinary ability preserved, cap/floor, player/normal slot/forbidden modes rejected.')
# Compare all possible RGB5 colors in native routine, index zero copied exactly.
def shade(c):
 r,g,b=c&31,(c>>5)&31,(c>>10)&31;l=(2*r+5*g+b+4)//8
 if l<=3:r,g,b=r//2,g//2,b//2
 else:
  h=(l-21)*2 if l>=22 else 0;r,g,b=min(31,2+(r+l)//5+h),min(31,(g+l)//8+h//3),min(31,6+(b+l)//4+h)
 return r|(g<<5)|(b<<10)
pi=0x06060000;po=pi+64
for start in range(0,32768,15):
 p=[0x7fff]+[min(32767,start+i) for i in range(15)]
 u.mem_write(pi,struct.pack('<16H',*p));call('FireOpalShadowMakePalette',pi,po)
 assert struct.unpack('<16H',u.mem_read(po,32))==tuple([p[0]]+[shade(c) for c in p[1:]])
 assert struct.unpack('<16H',u.mem_read(pi,32))==tuple(p)
print('PASS all 32,768 RGB5 colors, preserved transparent index zero and source palette.')
# Actual native sprite-loading function: intercept only graphics/VRAM driver IO.
p=[0x7c1f,0,31,31<<5,31<<10,0x7fff,0x4210,0x1234,0x2468,0x147a,0x0821,0x6b5a,0x4631,0x01ff,0x3def,0x0ccc]
u.mem_write(pi,struct.pack('<16H',*p))
g('gBattleSpritesDataPtr',0x06080000,4); put(0x06080000+f('BattleSpriteData','battlerData'),0x06081000,4)
g('gMonSpritesGfxPtr',0x06082000,4)
for i in range(4):put(0x06082000+f('MonSpritesGfx','spritesGfx')+4*i,0x06084000,4)
stub('GetIllusionMonPtr',lambda:0);stub('GetMonData2',lambda:v('SPECIES_MARACTUS') if arg(1)==v('MON_DATA_SPECIES') else 0)
stub('HandleLoadSpecialPokePic',lambda:0);stub('GetMonFrontSpritePal',lambda:pi)
stub('GetActiveGimmick',lambda:0)
loaded=[]
def loadpal():
 loaded.append((arg(1),bytes(u.mem_read(arg(0),arg(2)))))
 return 0
stub('LoadPalette',loadpal)
call('BattleLoadMonSpriteGfx',P,0);assert len(loaded)==2 and all(q[1]==struct.pack('<16H',*p) for q in loaded),loaded
loaded.clear();call('BattleLoadMonSpriteGfx',A,1)
shadow=struct.pack('<16H',p[0],*[shade(c) for c in p[1:]])
assert len(loaded)==2 and all(q[1]==shadow for q in loaded),loaded
put(sy['gBattlerPartyIndexes']+2,3,2);loaded.clear();call('BattleLoadMonSpriteGfx',A,1)
assert len(loaded)==2 and all(q[1]==struct.pack('<16H',*p) for q in loaded),loaded
put(sy['gBattlerPartyIndexes']+2,2,2)
print('PASS actual OBJ/BG sprite-load path: exact normal/Shadow palettes, normal switch restores both.')

waves=[0,128,256,384,256,128,0,-128,-256,-384,-256,-128]
for i in range(36): assert call('FireOpalShadowCryPitchOffset',i)&0xffff==waves[i%12]&0xffff
print('PASS 36 native warble samples, ~4.98Hz ±1.5 semitones.')
# Native cry routing using original species CryId; capture only at audio driver.
pitch=[];chorus=[];length=[];mod=[]; tone=[]
for name,sink in (('SetPokemonCryPitch',pitch),('SetPokemonCryChorus',chorus),('SetPokemonCryLength',length)):
 stub(name,lambda sink=sink:(sink.append(arg(0)) or 0))
stub('m4aMPlayVolumeControl',lambda:0);stub('m4aMPlayStop',lambda:0)
stub('SetPokemonCryTone',lambda:(tone.append(arg(0)) or 0x06070000))
stub('IsPokemonCryPlaying',lambda:1)
stub('m4aMPlayPitchControl',lambda:(mod.append(arg(2)&0xffff) or 0))
call('ResetTasks')
# Enemy marker active, same species on unmarked player and marked enemy.
sp=v('SPECIES_MARACTUS')
call('PlayCry_Battle',1,sp,25,v('CRY_MODE_NORMAL'),v('BATTLE_CRY_RELEASE_DOUBLE'))
assert pitch[-1]==14336 and chorus[-1]==32 and length[-1]==210 and len(tone)==1,(pitch,chorus,length,tone)
tid=call('FindTaskIdByFunc',sy['Task_ShadowCryWarble']|1);assert tid<16,tid
for i in range(12):call('Task_ShadowCryWarble',tid)
assert mod[-12:]==[x&0xffff for x in waves],mod
call('PlayCry_Battle',0,sp,25,v('CRY_MODE_NORMAL'),v('BATTLE_CRY_RELEASE_DOUBLE'))
assert pitch[-1]==15360 and chorus[-1]==0 and length[-1]==210 and tone[0]==tone[1]
assert call('FindTaskIdByFunc',sy['Task_ShadowCryWarble']|1)==255 and mod[-1]==0
call('PlayCry_Battle',1,sp,25,v('CRY_MODE_FAINT'),v('BATTLE_CRY_NORMAL'))
assert pitch[-1]==13416 and chorus[-1]==32
call('StopCry');assert call('FindTaskIdByFunc',sy['Task_ShadowCryWarble']|1)==255
print('PASS actual cry routing: same original species tone, shadow −4 semitones and chorus32, all 12 pitch steps; ordinary same species unaffected; faint mode preserved; cancel on normal and stop.')
call('FireOpalShadowReset');assert all(call('FireOpalShadowIsBattler',i)==0 for i in range(4))
print('PASS encounter mask reset; no persistent ability or party change.')
print('Private native CRC32',f'{zlib.crc32(rom):08X}','SHA256',hashlib.sha256(rom).hexdigest())
