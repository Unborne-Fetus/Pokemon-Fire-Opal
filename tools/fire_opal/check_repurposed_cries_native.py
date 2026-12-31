#!/usr/bin/env python3
"""Native linked repurposed cry verification without distributing ROM/audio.
Usage from repository root:
  python tools/fire_opal/check_repurposed_cries_native.py ARM_NM --capture /tmp/baseline.json
  python tools/fire_opal/check_repurposed_cries_native.py ARM_NM --baseline /tmp/baseline.json
Uses Python Unicorn to call the actual linked engine; audio driver parameters
are observed at the hardware boundary. Captures only IDs and hashes, not ROM.
"""
import argparse,hashlib,json,re,struct,subprocess,zlib
from pathlib import Path
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_HOOK_CODE
from unicorn.arm_const import *
R=Path.cwd(); B=0x08000000
ap=argparse.ArgumentParser();ap.add_argument('nm');g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--capture',type=Path);g.add_argument('--baseline',type=Path);a=ap.parse_args()
rom=(R/'Pokemon Fire Opal.gba').read_bytes()
sy={p[2]:int(p[0],16) for l in subprocess.check_output([a.nm,'-n',str(R/'pokeemerald.elf')],text=True).splitlines() if len(p:=l.split())==3 and re.fullmatch('[0-9a-fA-F]+',p[0])}
def data(addr,size):
    assert B<=addr and addr+size<=B+len(rom),(hex(addr),size)
    return rom[addr-B:addr-B+size]
def sha(x):return hashlib.sha256(x).hexdigest()
roster=struct.unpack('<838H',data(sy['sFireOpalRoster'],1676));assert len(set(roster))==838
source=(R/'src/fire_opal_roster.c').read_text().split('static const enum Species sFireOpalRoster[] = {',1)[1].split('};',1)[0]
names=re.findall(r'\bSPECIES_([A-Z0-9_]+),',source);assert len(names)==838
sid=dict(zip(names,roster))
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB);u.mem_map(B,0x2000000);u.mem_write(B,rom);u.mem_map(0x02000000,0x40000);u.mem_map(0x03000000,0x8000)
def put(p,x,n=4):u.mem_write(p,int(x).to_bytes(n,'little'))
def get(p,n=4):return int.from_bytes(u.mem_read(p,n),'little')
def arg(i):return u.reg_read([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3][i])
def call(name,*args):
    for i,x in enumerate(args[:4]):u.reg_write([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3][i],x)
    for i,x in enumerate(args[4:]):put(0x03007e00+4*i,x)
    u.reg_write(UC_ARM_REG_SP,0x03007e00);u.reg_write(UC_ARM_REG_LR,B|1);u.emu_start(sy[name]|1,B,count=1000000)
    assert u.reg_read(UC_ARM_REG_PC)==B,(name,hex(u.reg_read(UC_ARM_REG_PC)))
    return u.reg_read(UC_ARM_REG_R0)
counts=(sy['gCryTable_Reverse']-sy['gCryTable'])//12
assert sy['gCryTable_Reverse']-sy['gCryTable']==12*counts
def tone(i,reverse=False):
    t=sy['gCryTable_Reverse' if reverse else 'gCryTable']+12*(i-1);r=data(t,12)
    return t,struct.unpack_from('<I',r,4)[0],r[:4]+r[8:]
# Disabled stock IDs intentionally assert in SanitizeSpeciesId: compare their
# raw linked record fields without executing an invalid lookup. The compiled
# GetCryIdBySpecies loads the 16-bit cry ID at byte 57 in the 264B record.
species_size=next(int(x.split()[1],16) for x in subprocess.check_output([a.nm,'-S',str(R/'pokeemerald.elf')],text=True).splitlines() if len(x.split())==4 and x.split()[3]=='gSpeciesInfo')//2048
assert species_size==264
ids=[int.from_bytes(data(sy['gSpeciesInfo']+s*species_size+57,2),'little') for s in range(2048)]
assert all(call('GetCryIdBySpecies',s)==ids[s] for s in roster)
if a.capture:
    pointers=sorted({tone(i)[1] for i in range(1,counts+1)})
    maplen={p:n-p for p,n in zip(pointers,pointers[1:]+[sy['DirectSoundWaveData_register_noise']])}
    old=[]
    for i in range(1,counts+1):
        _,p,meta=tone(i);_,rp,rmeta=tone(i,True);assert rp==p
        n=maplen[p];assert n>16
        old.append(dict(id=i,length=n,sha256=sha(data(p,n)),tone=meta.hex(),reverse_tone=rmeta.hex()))
    payload=dict(cry_count=counts,roster=list(roster),species_cry_ids=ids,old_tones=old,baseline_crc32=f'{zlib.crc32(rom):08X}',baseline_sha256=sha(rom))
    a.capture.write_text(json.dumps(payload,indent=2)+'\n')
    print('Captured read-only baseline',counts,'existing cry samples and exact 2048 species IDs, 838 roster.',payload['baseline_crc32'])
    raise SystemExit
base=json.loads(a.baseline.read_text());manifest=json.loads((R/'tools/fire_opal/repurposed_cries_manifest.json').read_text());entries=manifest['entries'];assert len(entries)==755
assert list(roster)==base['roster'] and counts==base['cry_count']
expected={sid[e['species']]:e['cry_id'] for e in entries}
assert len(expected)==755
for sp in range(2048):
    assert ids[sp]==expected.get(sp,base['species_cry_ids'][sp]),(sp,ids[sp],base['species_cry_ids'][sp])
assert ids[sid['FO_TROPIUS_ALEBRIJE']]==base['species_cry_ids'][sid['FO_TROPIUS_ALEBRIJE']]!=0
for e in base['old_tones']:
    _,p,t=tone(e['id']);_,rp,rt=tone(e['id'],True)
    assert p==rp and t.hex()==e['tone'] and rt.hex()==e['reverse_tone'] and sha(data(p,e['length']))==e['sha256'],e['id']
print('PASS all 838 roster IDs; all 2048 cry assignments only 755 intended changes; exactly',base['cry_count'],'existing original cry sample payloads and normal/reverse tone settings byte-identical; Tropius retained.')
used={0,base['species_cry_ids'][1199],base['species_cry_ids'][1310]}|{base['species_cry_ids'][sp] for sp in roster}
assert len({e['cry_id'] for e in entries})==755
for e in entries:
    i=e['cry_id'];donor=e['donor_species_id'];assert donor not in roster and donor not in (0,1199,1310) and i not in used and ids[donor]==i
    _,p,t=tone(i);_,rp,rt=tone(i,True);assert p==rp and t[0]==0x20 and rt[0]==0x30
print('PASS 755 distinct existing absent-stock donor cry IDs; no bank changes; no donor cry belongs to an active roster species or active form.')
# Exercise normal, faint and reverse playback on all 755 species. The existing
# Shadow effect is additionally tested through the marked opponent battle route.
hooks={};calls=[];pitch=[];chorus=[]
def hook(uc,p,size,d):
    if p in hooks:
        uc.reg_write(UC_ARM_REG_R0,hooks[p]()&0xffffffff);uc.reg_write(UC_ARM_REG_PC,uc.reg_read(UC_ARM_REG_LR))
u.hook_add(UC_HOOK_CODE,hook)
def stub(n,f):hooks[sy[n]&~1]=f
stub('SetPokemonCryTone',lambda:(calls.append(arg(0)) or 0x0203f000))
stub('SetPokemonCryPitch',lambda:(pitch.append(arg(0)) or 0));stub('SetPokemonCryChorus',lambda:(chorus.append(arg(0)) or 0))
stub('IsPokemonCryPlaying',lambda:1);stub('m4aMPlayPitchControl',lambda:0);stub('m4aMPlayVolumeControl',lambda:0);stub('m4aMPlayStop',lambda:0)
call('ResetTasks')
for e in entries:
    sp=sid[e['species']];i=expected[sp]
    for mode,expectedpitch,rev in ((0,15360,False),(5,14440,False),(9,15200,True)):
        prior=len(calls);call('PlayCryInternal',sp,25,100,4,mode)
        assert len(calls)==prior+1 and calls[-1]==tone(i,rev)[0] and pitch[-1]==expectedpitch,(e['species'],mode,calls[-1],pitch[-1])
print('PASS 2,265 actual normal/faint/reversed cry dispatch calls for all 755 species, exact native tone pointer and pitch.')
# Shadow metadata gate from verified production integration. gParties is a fixed
# native array; get its stride from the symbol size (four trainers, six mons).
# Use actual engine runtime setup without a permanent trainer assignment.
size=None
for l in subprocess.check_output([a.nm,'-S',str(R/'pokeemerald.elf')],text=True).splitlines():
    p=l.split()
    if len(p)==4 and p[3]=='gParties':size=int(p[1],16)
assert size and size%4==0
put(sy['gBattleTypeFlags'],8);put(sy['gBattlersCount'],2,1);put(sy['gBattlerPositions'],0x0100,2);put(sy['gBattlerPartyIndexes']+2,0,2)
call('FireOpalShadowBeginTrainerSetup');call('FireOpalShadowTrackTrainerMon',sy['gParties']+size//4,0,401);call('FireOpalShadowEndTrainerSetup')
assert call('FireOpalShadowIsBattler',1)==1 and call('FireOpalShadowIsBattler',0)==0
for e in entries:
    sp=sid[e['species']];i=expected[sp]
    prior=len(calls);call('PlayCry_Battle',1,sp,25,0,1)
    assert len(calls)==prior+1 and calls[-1]==tone(i)[0] and pitch[-1]==14336 and chorus[-1]==32,(e['species'],pitch[-1],chorus[-1])
call('FireOpalShadowReset');call('StopCry')
print('PASS all 755 actual marked-opponent Shadow cry dispatches, same original native tone, pitch -4 semitones/chorus32; player slot unmarked.')
print('Private native CRC32',f'{zlib.crc32(rom):08X}','SHA256',sha(rom),'new sample bytes',0)
