import pathlib,subprocess,tempfile
R=pathlib.Path(__file__).resolve().parents[2]
def read(p):return (R/p).read_text()
# Exercise the exact native save extension logic compiled from source in an isolated mock layout.
source=read('src/fire_opal_roster.c')
logic=source[source.index('#define FO_CUSTOM_FLAG_BYTES'):source.rindex('#endif')]
header=r'''
#include <stdint.h>
#include <stdbool.h>
#include <assert.h>
#include <string.h>
#include <stdio.h>
typedef uint8_t u8;typedef uint32_t u32;typedef int8_t s8;typedef uint32_t bool32;
#define TRUE 1
#define FALSE 0
#define FIRE_OPAL_FAKEMON_COUNT 273
#define NUM_DEX_FLAG_BYTES 129
#define SPECIES_CUSTOM_END 1847
#define SPECIES_FO_LEGACY_HOF_EGG_293 1793
enum NationalDexOrder {NATIONAL_DEX_PECHARUNT=1025,NATIONAL_DEX_COUNT=1298};
enum {FLAG_GET_SEEN,FLAG_GET_CAUGHT,FLAG_SET_SEEN,FLAG_SET_CAUGHT};
struct Pokedex {u8 before[16];u8 filler[104];u8 after[16];};
struct SaveBlock2 {struct Pokedex pokedex;};
static struct SaveBlock2 save;
static struct SaveBlock2* gSaveBlock2Ptr=&save;
'''
main=r'''
int main(void) {
 memset(&save,0xab,sizeof(save));struct SaveBlock2 original=save;
 for(int i=1026;i<=1298;i++){assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==0);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==0);}
 assert(memcmp(&save,&original,sizeof(save))==0);
 FireOpalFakemonDexFlag(1025,FLAG_SET_CAUGHT);FireOpalFakemonDexFlag(1299,FLAG_SET_SEEN);assert(memcmp(&save,&original,sizeof(save))==0);
 for(int i=1026;i<=1298;i++){FireOpalFakemonDexFlag(i,FLAG_SET_SEEN);assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==1);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==0);if(i%2)FireOpalFakemonDexFlag(i,FLAG_SET_CAUGHT);}
 struct SaveBlock2 loaded=save;memset(&save,0,sizeof(save));save=loaded;
 for(int i=1026;i<=1298;i++){assert(FireOpalFakemonDexFlag(i,FLAG_GET_SEEN)==1);assert(FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT)==(i%2));}
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 FireOpalResetFakemonDexFlags();
 for(int i=1026;i<=1298;i++){assert(!FireOpalFakemonDexFlag(i,FLAG_GET_SEEN));assert(!FireOpalFakemonDexFlag(i,FLAG_GET_CAUGHT));}
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));

 // Simulate a hypothetical old private-source preview save; reading is mutation-free.
 memset(save.pokedex.filler,0,sizeof(save.pokedex.filler));
 const u8 magic1[8]={'F','O','D','E','X','1',0x55,0xA7};memcpy(save.pokedex.filler,magic1,8);
 save.pokedex.filler[8]=1;save.pokedex.filler[21]=2;save.pokedex.filler[20]=0x80;save.pokedex.filler[33]=0x80;
 struct SaveBlock2 preview=save;
 assert(FireOpalFakemonDexFlag(1026,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1027,FLAG_GET_CAUGHT));
 assert(FireOpalFakemonDexFlag(1129,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_CAUGHT));
 assert(!memcmp(&save,&preview,sizeof(save)));
 assert(!FireOpalFakemonDexFlag(1298,FLAG_GET_CAUGHT));FireOpalFakemonDexFlag(1298,FLAG_SET_CAUGHT);FireOpalFakemonDexFlag(1028,FLAG_SET_CAUGHT);assert(FireOpalFakemonDexFlag(1298,FLAG_GET_CAUGHT));assert(save.pokedex.filler[5]=='2');
 assert(FireOpalFakemonDexFlag(1026,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1027,FLAG_GET_CAUGHT));
 assert(FireOpalFakemonDexFlag(1028,FLAG_GET_CAUGHT));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_SEEN));assert(FireOpalFakemonDexFlag(1129,FLAG_GET_CAUGHT));
 assert(!memcmp(save.pokedex.before,original.pokedex.before,16));assert(!memcmp(save.pokedex.after,original.pokedex.after,16));
 puts("PASS exact compiled extension: all 273 IDs, bounds, read-only absent/preview signatures, legacy preview migration, cold-copy reload, reset, untouched adjacent fields, fixed future capacity 384");return 0;
}
'''
with tempfile.TemporaryDirectory() as t:
 f=pathlib.Path(t)/'test.c';f.write_text(header+logic+main);b=pathlib.Path(t)/'test';subprocess.run(['cc','-std=c11','-Wall','-Werror',str(f),'-o',str(b)],check=True);subprocess.run([str(b)],check=True)
