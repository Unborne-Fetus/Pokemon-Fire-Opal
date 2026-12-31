"""Exercise actual native credits and starter functions with stubs; no game/save I/O."""
import pathlib, subprocess, tempfile
R=pathlib.Path(__file__).resolve().parents[2]
s=(R/'src/credits.c').read_text(); a=s.index('static void DeterminePokemonToShow(void)\n{'); b=s.index('\n#endif // !IS_FRLG',a); credits=s[a:b]
s=(R/'src/starter_choose.c').read_text();a=s.index('u16 GetStarterPokemon(u16 chosenStarterId)\n{');b=s.index('\nstatic void VblankCB_StarterChoose',a);starter=s[a:b]
header='''
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
typedef uint16_t u16;
#define NATIONAL_DEX_COUNT 1245
#define NUM_MON_SLIDES 71
#define STARTER_MON_COUNT 3
#define FLAG_GET_CAUGHT 1
#define VAR_STARTER_MON 1
#define NATIONAL_DEX_NONE 0
enum NationalDexOrder { DUMMY=0 };
static u16 sStarterMon[]={252,909,258};
static unsigned chosen, calls, randomValue, flags[NATIONAL_DEX_COUNT+1];
static struct {u16 monToShow[NUM_MON_SLIDES];u16 imgCounter,nextImgPos,currShownMon,numMonToShow,caughtMonIds[NATIONAL_DEX_COUNT],numCaughtMon,unused[7];} data,*sCreditsData=&data;
static unsigned VarGet(unsigned n){assert(n==VAR_STARTER_MON);return chosen;}
static enum NationalDexOrder SpeciesToNationalPokedexNum(u16 n){return n;}
static int GetSetPokedexFlag(unsigned n,unsigned mode){assert(n>0&&n<=NATIONAL_DEX_COUNT&&mode==FLAG_GET_CAUGHT);return flags[n];}
static unsigned Random(void){assert(data.numCaughtMon>0);calls++;return randomValue;}
static void reset(void){memset(&data,0,sizeof(data));memset(flags,0,sizeof(flags));chosen=calls=randomValue=0;}
'''
main='''
int main(void){
 reset();assert(GetStarterPokemon(0)==252&&GetStarterPokemon(1)==909&&GetStarterPokemon(2)==258&&GetStarterPokemon(3)==252&&GetStarterPokemon(65535)==252);
 DeterminePokemonToShow();assert(data.numMonToShow==71&&calls==1);for(int i=0;i<71;i++)assert(data.monToShow[i]==252);
 reset();flags[1245]=1;DeterminePokemonToShow();assert(calls==1&&data.numMonToShow==71);for(int i=0;i<70;i++)assert(data.monToShow[i]==1245);assert(data.monToShow[70]==252);
 reset();for(int i=1;i<=100;i++)flags[i]=1;DeterminePokemonToShow();assert(calls==71&&data.monToShow[70]==252);
 reset();for(int i=1;i<=71;i++)flags[i]=1;flags[252]=1;randomValue=72;DeterminePokemonToShow();assert(calls==71&&data.monToShow[70]==252);
 reset();for(int i=1;i<=1245;i++)flags[i]=1;randomValue=1244;DeterminePokemonToShow();assert(calls==71&&data.monToShow[0]==1245&&data.monToShow[70]==252);
 puts("PASS 6 actual native credit selection and starter boundary cases, including final custom ID, no catches, absent starter, all slots; UBSan clean.");return 0;
}
'''
with tempfile.TemporaryDirectory() as d:
 p=pathlib.Path(d)/'credits.c';p.write_text(header+starter+credits+main);out=p.with_suffix('');subprocess.run(['cc','-std=c11','-Wall','-Werror','-fsanitize=undefined,bounds','-fno-sanitize-recover=all',str(p),'-o',str(out)],check=True);subprocess.run([str(out)],check=True)
