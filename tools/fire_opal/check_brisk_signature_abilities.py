"""Exact linked ability assignments and native battle function tests; no playthrough."""
from pathlib import Path
import subprocess, tempfile, struct, sys, re, json, zlib, hashlib
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_CODE
from unicorn.arm_const import *
R=Path.cwd(); CC=Path(sys.argv[1]); NM=CC.with_name('arm-none-eabi-nm'); BASE=0x08000000
oldelf=Path(sys.argv[2]);oldrom=Path(sys.argv[3]); newelf=R/'pokeemerald.elf';newrom=R/'Pokemon Fire Opal.gba'
consts='ABILITY_NOPALES ABILITY_SOLAR_FLEET ABILITY_FLAME_TONGUE ABILITY_CHROMATOPHORES ABILITY_FLOATING_WISP ABILITY_WATER_ABSORB ABILITY_CHLOROPHYLL ABILITY_STORM_DRAIN ABILITY_SOLAR_POWER ABILITY_EARLY_BIRD ABILITY_GLUTTONY ABILITY_FLASH_FIRE ABILITY_WHITE_SMOKE ABILITY_COLOR_CHANGE ABILITY_NONE ABILITY_PROTEAN ABILITY_CURSED_BODY ABILITY_LEVITATE SPECIES_FO_1060 SPECIES_MARACTUS SPECIES_SUNFLORA SPECIES_SUNKERN SPECIES_HEATMOR SPECIES_KECLEON SPECIES_GENGAR SPECIES_MINIOR_CORE_RED SPECIES_MAUSHOLD_FOUR HOLD_EFFECT_NONE HOLD_EFFECT_UTILITY_UMBRELLA BATTLE_TYPE_LINK BATTLE_TYPE_DOUBLE B_WEATHER_SUN_NORMAL B_WEATHER_RAIN_NORMAL STAT_SPEED DEFAULT_STAT_STAGE MAX_STAT_STAGE TYPE_WATER TYPE_FIRE TYPE_NORMAL TYPE_BUG TYPE_GROUND TYPE_GHOST TYPE_POISON TYPE_MYSTERY MOVE_WATER_GUN MOVE_SURF MOVE_EMBER MOVE_EARTHQUAKE MOVE_TACKLE MOVE_FIRE_PUNCH TARGET_BOTH TARGET_SELECTED'.split()
offsets={'SpeciesInfo':['abilities'],'BattlePokemon':['species','attack','defense','speed','spAttack','spDefense','statStages','ability','types','hp','maxHP','level'],'DamageContext':['move','chosenMove','baseMove','moveType','typeEffectivenessModifier','abilities','holdEffects'],'AiLogicData':['abilities'],'BattleStruct':['passiveHpUpdate','moveTarget'],'BattleCalcValues':['abilities']}
src='#include "global.h"\n#include "battle.h"\n#include "battle_util.h"\n#include "constants/species.h"\n#include "constants/abilities.h"\n#include "constants/moves.h"\n'
for c in consts:src+=f'char val_{c}[{c}+1];\n'
for s,fields in offsets.items():
 src+=f'char sz_{s}[sizeof(struct {s})+1];\n'
 for f in fields:src+=f'char off_{s}_{f}[offsetof(struct {s},{f})+1];\n'
src+='char sz_ability[sizeof(enum Ability)+1];\nchar sz_move[sizeof(enum Move)+1];\nchar sz_type[sizeof(enum Type)+1];\nchar sz_hold[sizeof(enum HoldEffect)+1];\n'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'probe.c';p.write_text(src);o=p.with_suffix('.o')
 subprocess.run([str(CC),'-mthumb','-march=armv4t','-mabi=apcs-gnu','-std=gnu17','-DMODERN=1','-DTESTING=0','-DEMERALD','-iquote',str(R/'include'),'-c',str(p),'-o',str(o)],check=True)
 off={a[3]:int(a[1],16)-1 for l in subprocess.check_output([str(NM),'-S',str(o)],text=True).splitlines() if len(a:=l.split())==4}
def val(x):return off['val_'+x]
def o(s,f):return off['off_'+s+'_'+f]
def symbols(p):return {a[2]:int(a[0],16) for l in subprocess.check_output([str(NM),'-n',str(p)],text=True).splitlines() if len(a:=l.split())==3 and re.fullmatch('[0-9a-fA-F]+',a[0])}
sy=symbols(newelf);oldsy=symbols(oldelf);nb=newrom.read_bytes();ob=oldrom.read_bytes()
def unpack_abilities(b,sym,sp):
 start=sym['gSpeciesInfo']-BASE+sp*off['sz_SpeciesInfo']+o('SpeciesInfo','abilities')
 return tuple(int.from_bytes(b[start+i*off['sz_ability']:start+(i+1)*off['sz_ability']],'little') for i in range(3))
roster=struct.unpack_from('<838H',nb,sy['sFireOpalRoster']-BASE);oldroster=struct.unpack_from('<838H',ob,oldsy['sFireOpalRoster']-BASE)
assert roster==oldroster and len(set(roster))==838
expected={'SPECIES_FO_1060':(0,'ABILITY_NOPALES'),'SPECIES_SUNFLORA':(0,'ABILITY_SOLAR_FLEET'),'SPECIES_HEATMOR':(0,'ABILITY_FLAME_TONGUE'),'SPECIES_KECLEON':(0,'ABILITY_CHROMATOPHORES'),'SPECIES_GENGAR':(2,'ABILITY_FLOATING_WISP')}
ex={val(k):(slot,val(a)) for k,(slot,a) in expected.items()}
for sp in set(roster)|{val('SPECIES_MINIOR_CORE_RED'),val('SPECIES_MAUSHOLD_FOUR')}:
 before=unpack_abilities(ob,oldsy,sp);after=unpack_abilities(nb,sy,sp);want=list(before)
 if sp in ex:slot,ability=ex[sp];want[slot]=ability
 assert tuple(want)==after,(sp,before,after,want)
for k,(slot,a) in expected.items():print(k,'slot',slot,unpack_abilities(ob,oldsy,val(k)),'->',unpack_abilities(nb,sy,val(k)),a,val(a))
assert unpack_abilities(nb,sy,val('SPECIES_MARACTUS'))==tuple(val(a) for a in ('ABILITY_WATER_ABSORB','ABILITY_CHLOROPHYLL','ABILITY_STORM_DRAIN'))
assert unpack_abilities(nb,sy,val('SPECIES_SUNKERN'))==tuple(val(a) for a in ('ABILITY_CHLOROPHYLL','ABILITY_SOLAR_POWER','ABILITY_EARLY_BIRD'))
print('PASS all 838 roster indices and all 840 enabled species/form ability triples; exactly five slot changes. Explicit Maractus/Sunkern unchanged.')
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(BASE,0x2000000);u.mem_write(BASE,nb);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000);u.mem_map(0x06000000,0x200000)
def put(addr,v,n=1):u.mem_write(addr,int(v).to_bytes(n,'little'))
def g(n,v,sz=1):put(sy[n],v,sz)
def bm(i,f,v,n=1):put(sy['gBattleMons']+off['sz_BattlePokemon']*i+o('BattlePokemon',f),v,n)
def enum(n):return val(n)
def call(n,*args):
 for reg,a in zip([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3],args):u.reg_write(reg,a)
 u.reg_write(UC_ARM_REG_SP,0x03007e00);u.reg_write(UC_ARM_REG_LR,BASE|1);u.emu_start(sy[n]|1,BASE,count=1000000)
 assert u.reg_read(UC_ARM_REG_PC)==BASE,(n,hex(u.reg_read(UC_ARM_REG_PC)))
 return u.reg_read(UC_ARM_REG_R0)
# Synthetic battle context; call native functions, not a game session.
g('gBattleStruct',0x06010000,4);g('gAiLogicData',0x06030000,4);g('gBattleTypeFlags',val('BATTLE_TYPE_LINK')|val('BATTLE_TYPE_DOUBLE'),4);g('gBattlersCount',4)
u.mem_write(sy['gBattlerPositions'],bytes(range(4)))
for i in range(4):
 for f in ('attack','defense','speed','spAttack','spDefense'):bm(i,f,100,2)
 bm(i,'level',50);bm(i,'hp',400,2);bm(i,'maxHP',400,2);bm(i,'species',val('SPECIES_KECLEON'),2)
 bm(i,'types',val('TYPE_NORMAL'),off['sz_type']);put(sy['gBattleMons']+off['sz_BattlePokemon']*i+o('BattlePokemon','types')+off['sz_type'],val('TYPE_NORMAL'),off['sz_type']);put(sy['gBattleMons']+off['sz_BattlePokemon']*i+o('BattlePokemon','types')+2*off['sz_type'],val('TYPE_MYSTERY'),off['sz_type'])
 u.mem_write(sy['gBattleMons']+off['sz_BattlePokemon']*i+o('BattlePokemon','statStages'),bytes([val('DEFAULT_STAT_STAGE')])*8)
# Isolated only weather/ability provider hooks (do not replace ability mechanic).
weather=0; active=[0,0,0,0];hooks={}
def stub(name,fn):hooks[sy[name]&~1]=fn
def hook(uc,addr,size,data):
 if addr in hooks:
  uc.reg_write(UC_ARM_REG_R0,hooks[addr]())
  uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR))
u.hook_add(UC_HOOK_CODE,hook)
stub('GetWeather',lambda:weather);stub('GetBattlerAbility',lambda:active[u.reg_read(UC_ARM_REG_R0)]);stub('GetBattlerAbilityInternal',lambda:active[u.reg_read(UC_ARM_REG_R0)])
def speed(stage,ability,hold='HOLD_EFFECT_NONE'):
 put(sy['gBattleMons']+o('BattlePokemon','statStages')+val('STAT_SPEED'),val('DEFAULT_STAT_STAGE')+stage)
 return call('GetBattlerTotalSpeedStat',0,val(ability),val(hold))
for stage in (0,2,4,6):
 weather=0; normal=speed(stage,'ABILITY_NONE'); assert speed(stage,'ABILITY_SOLAR_FLEET')==normal
 weather=val('B_WEATHER_SUN_NORMAL');expectedSpeed=100*(min(stage+3,6)+2)//2
 assert speed(stage,'ABILITY_SOLAR_FLEET')==expectedSpeed,(stage,expectedSpeed,speed(stage,'ABILITY_SOLAR_FLEET'))
 assert speed(stage,'ABILITY_SOLAR_FLEET','HOLD_EFFECT_UTILITY_UMBRELLA')==normal
weather=val('B_WEATHER_RAIN_NORMAL');assert speed(2,'ABILITY_SOLAR_FLEET')==200
print('PASS native Solar Fleet +3 temporary speed, stage cap, no double-stage multiplier, no sun/umbrella/rain.')
ctx=0x06050000
def context(move,typ,ab0='ABILITY_NONE',ab1='ABILITY_NONE'):
 u.mem_write(ctx,bytes(off['sz_DamageContext']));put(ctx,(1<<3)|(80<<6),4) # attacker 0, defender 1, fixed base power 80
 for f in ('move','chosenMove','baseMove'):put(ctx+o('DamageContext',f),val(move),off['sz_move'])
 put(ctx+o('DamageContext','moveType'),val(typ),off['sz_type']);put(ctx+o('DamageContext','typeEffectivenessModifier'),4096,2)
 for i,a in enumerate((ab0,ab1,'ABILITY_NONE','ABILITY_NONE')):put(ctx+o('DamageContext','abilities')+i*off['sz_ability'],val(a),off['sz_ability'])
 return ctx
for move,typ,ab,want in [('MOVE_WATER_GUN','TYPE_WATER','ABILITY_NOPALES',1),('MOVE_EMBER','TYPE_FIRE','ABILITY_NOPALES',0),('MOVE_EARTHQUAKE','TYPE_GROUND','ABILITY_FLOATING_WISP',1),('MOVE_EMBER','TYPE_FIRE','ABILITY_FLOATING_WISP',0)]:
 assert call('CanAbilityAbsorbMove',context(move,typ,ab1=ab))==want,(move,ab)
assert not call('IsBattlerGrounded',1,val('ABILITY_FLOATING_WISP'),val('HOLD_EFFECT_NONE'))
print('PASS native Nopales Water immunity and Floating Wisp Ground immunity/airborne flag.')
# Native move-target logic using a known active ability provider.
active[0]=val('ABILITY_FLAME_TONGUE');assert call('GetBattlerMoveTargetType',0,val('MOVE_EMBER'))==val('TARGET_BOTH')
active[0]=0;active[2]=val('ABILITY_NOPALES');assert call('GetBattlerMoveTargetType',0,val('MOVE_SURF'))==val('TARGET_SELECTED')
active[2]=0;assert call('GetBattlerMoveTargetType',0,val('MOVE_EMBER'))==val('TARGET_SELECTED')
# Known AI ability values: independent prediction must agree.
for i,a in enumerate([val('ABILITY_FLAME_TONGUE'),0,val('ABILITY_NOPALES'),0]):put(0x06030000+o('AiLogicData','abilities')+i*off['sz_ability'],a,off['sz_ability'])
assert call('AI_GetBattlerMoveTargetType',0,val('MOVE_EMBER'))==val('TARGET_BOTH')
assert call('AI_GetBattlerMoveTargetType',0,val('MOVE_SURF'))==val('TARGET_SELECTED')
print('PASS native actual and AI targeting: Flame Tongue hits both foes, Nopales collapses spread Water targeting.')
# Damage function on synthetic party context, no random factor.
neutral=call('CalcTypeEffectivenessMultiplier',context('MOVE_EMBER','TYPE_FIRE'))
resisted=call('CalcTypeEffectivenessMultiplier',context('MOVE_EMBER','TYPE_FIRE',ab1='ABILITY_CHROMATOPHORES'))
assert (neutral,resisted)==(4096,2048),(neutral,resisted)
print('PASS native Chromatophores resistance, actual type effectiveness modifier.')
print('Private native source build CRC32',f'{zlib.crc32(nb):08X}','SHA256',hashlib.sha256(nb).hexdigest())
# Damage ratios with deterministic fixed base power and equal stats.
d0=call('CalculateMoveDamageVars',context('MOVE_EMBER','TYPE_FIRE'))
d1=call('CalculateMoveDamageVars',context('MOVE_EMBER','TYPE_FIRE',ab1='ABILITY_NOPALES'))
assert d0>0 and d1==max(1,d0//4),(d0,d1)
bm(1,'types',val('TYPE_BUG'));put(sy['gBattleMons']+off['sz_BattlePokemon']+o('BattlePokemon','types')+off['sz_type'],val('TYPE_BUG'))
d2=call('CalculateMoveDamageVars',context('MOVE_TACKLE','TYPE_NORMAL'))
d3=call('CalculateMoveDamageVars',context('MOVE_TACKLE','TYPE_NORMAL',ab0='ABILITY_FLAME_TONGUE'))
assert d2>0 and d3==d2*3//2,(d2,d3)
d4=call('ApplyModifiersAfterDmgRoll',context('MOVE_FIRE_PUNCH','TYPE_FIRE'),40)
d5=call('ApplyModifiersAfterDmgRoll',context('MOVE_FIRE_PUNCH','TYPE_FIRE',ab0='ABILITY_CHROMATOPHORES'),40)
assert d4>0 and d5==d4*3//2,(d4,d5)
print('PASS actual native damage modifiers: Nopales Fire damage',d0,'->',d1,'Flame Tongue Bug damage',d2,'->',d3,'Chromatophores nonmatching STAB',d4,'->',d5)
bm(1,'hp',200,2)
assert call('CanAbilityAbsorbMove',context('MOVE_WATER_GUN','TYPE_WATER',ab1='ABILITY_NOPALES'))==1
heal=int.from_bytes(u.mem_read(0x06010000+o('BattleStruct','passiveHpUpdate')+2,2),'little',signed=True)
assert heal==-100,heal
print('PASS Nopales schedules actual quarter-max-HP heal (100/400).')
cv=0x06060000
u.mem_write(cv,bytes(off['sz_BattleCalcValues']))
put(cv,1<<3);put(cv+2,val('MOVE_WATER_GUN'),2)
put(cv+o('BattleCalcValues','abilities')+2*off['sz_ability'],val('ABILITY_NOPALES'),off['sz_ability'])
active[:]=[0,0,val('ABILITY_NOPALES'),0]
# Ignore unrelated battle-history bookkeeping only; target code remains native.
stub('RecordAbilityBattle',lambda:0)
call('CancelerSetTargets',cv)
result=int.from_bytes(u.mem_read(cv,4),'little')
assert ((result>>3)&7)==2,hex(result)
assert int.from_bytes(u.mem_read(0x06010000+o('BattleStruct','moveTarget'),2),'little')==2
print('PASS Nopales native canceller redirects targeted Water Gun from opponent to living ally slot2.')
