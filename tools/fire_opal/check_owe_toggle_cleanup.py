"""Compile the exact native UpdateOverworldWildEncounter gate/cleanup prefix
with native calls mocked; no gameplay, real save or unrelated content change."""
import pathlib,subprocess,tempfile
R=pathlib.Path(__file__).resolve().parents[2];src=(R/'src/wild_encounter_ow.c').read_text()
a=src.index('void UpdateOverworldWildEncounter(void)\n{');b=src.index('    struct ObjectEvent* player',a)
body=src[a:b]+'    continued++;\n}\n'
header=r'''
#include <assert.h>
#include <stdio.h>
#include <stdint.h>
typedef uint32_t bool32;
#define TRUE 1
#define FALSE 0
#define OWE_NO_ENCOUNTER_SET 65535
#define OWE_GENERATED 1
#define DN_FLAG_SEARCHING 0
#define WE_OWE_FLAG_DISABLED 1
#define WE_FLAG_NO_ENCOUNTER 2
#define LAYOUT_BATTLE_FRONTIER_BATTLE_PIKE_ROOM_WILD_MONS 5
#define LAYOUT_BATTLE_FRONTIER_BATTLE_PYRAMID_FLOOR 6
static unsigned sOWESpawnCountdown,active,manual,lock,flags,water,header,visible,enabled,pike,pyramid,hill,despawn,spawnTimer,continued,headerCalls;
static struct {unsigned mapLayoutId;} gMapHeader;
#define WE_OW_ENCOUNTERS enabled
#define WE_OWE_BATTLE_PIKE pike
#define WE_OWE_BATTLE_PYRAMID pyramid
static bool32 ShouldSpawnWaterOWE(void){return water;}
static bool32 ArePlayerFieldControlsLocked(void){return lock;}
static bool32 FlagGet(unsigned n){return (flags>>n)&1;}
static bool32 FireOpalOverworldEncountersEnabled(void){return visible;}
static bool32 CheckCurrentWildMonHeaderForOWE(bool32 a){assert(a==water);headerCalls++;return header;}
static bool32 InTrainerHillChallenge(void){return hill;}
static unsigned GetNumberOfActiveOWEs(unsigned type){assert(type==OWE_GENERATED);return active;}
static void DespawnAllOverworldWildEncounters(unsigned type,unsigned value){assert(type==OWE_GENERATED&&value==0);despawn++;active=0;}
static void SetMinimumOWESpawnTimer(void){spawnTimer++;sOWESpawnCountdown=10;}
static void reset(void){lock=flags=water=hill=despawn=spawnTimer=continued=headerCalls=0;active=2;manual=1;enabled=pike=pyramid=visible=1;header=0;sOWESpawnCountdown=5;gMapHeader.mapLayoutId=0;}
'''
main=r'''
int main(void){
 reset();visible=0;UpdateOverworldWildEncounter();assert(despawn==1&&active==0&&manual==1&&sOWESpawnCountdown==OWE_NO_ENCOUNTER_SET&&headerCalls==0);
 UpdateOverworldWildEncounter();assert(despawn==1&&headerCalls==0);
 reset();visible=0;sOWESpawnCountdown=OWE_NO_ENCOUNTER_SET;UpdateOverworldWildEncounter();assert(despawn==1&&active==0);
 reset();visible=0;sOWESpawnCountdown=OWE_NO_ENCOUNTER_SET;active=0;UpdateOverworldWildEncounter();assert(despawn==0);
 reset();flags=1u<<WE_OWE_FLAG_DISABLED;UpdateOverworldWildEncounter();assert(despawn==1&&headerCalls==0);
 reset();flags=1u<<WE_FLAG_NO_ENCOUNTER;UpdateOverworldWildEncounter();assert(despawn==1&&headerCalls==0);
 reset();enabled=0;UpdateOverworldWildEncounter();assert(despawn==1&&headerCalls==0);
 reset();hill=1;UpdateOverworldWildEncounter();assert(despawn==1);
 reset();pike=0;gMapHeader.mapLayoutId=5;UpdateOverworldWildEncounter();assert(despawn==1);
 reset();pyramid=0;gMapHeader.mapLayoutId=6;UpdateOverworldWildEncounter();assert(despawn==1);
 reset();lock=1;visible=0;UpdateOverworldWildEncounter();assert(despawn==0&&active==2&&headerCalls==0);
 lock=0;UpdateOverworldWildEncounter();assert(despawn==1);
 reset();flags=1u<<DN_FLAG_SEARCHING;visible=0;UpdateOverworldWildEncounter();assert(despawn==0&&active==2&&headerCalls==0);
 reset();visible=1;header=0;UpdateOverworldWildEncounter();assert(despawn==0&&headerCalls==1&&sOWESpawnCountdown==5&&continued==0);
 reset();header=1;sOWESpawnCountdown=OWE_NO_ENCOUNTER_SET;UpdateOverworldWildEncounter();assert(spawnTimer==1&&sOWESpawnCountdown==9&&headerCalls==1&&despawn==0);
 reset();header=1;UpdateOverworldWildEncounter();assert(sOWESpawnCountdown==4&&continued==0);
 reset();header=1;sOWESpawnCountdown=0;water=1;UpdateOverworldWildEncounter();assert(continued==1&&despawn==0);
 puts("PASS 17 native OWE cleanup/gate situations, no-header shore toggle, active sentinel, disable flags, manual unchanged, lock/DexNav and enabled spawn preserved.");return 0;
}
'''
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)/'owe.c';p.write_text(header+body+main);out=p.with_suffix('');subprocess.run(['cc','-std=c11','-Wall','-Werror',str(p),'-o',str(out)],check=True);subprocess.run([str(out)],check=True)
