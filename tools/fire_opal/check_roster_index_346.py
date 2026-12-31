"""Compile exact native regional roster lookup in a host unit harness, with
stub NationalDex metadata for original official species only. Native linked
record checker independently verifies actual ROM metadata."""
import pathlib,re,subprocess,tempfile,json
R=pathlib.Path(__file__).resolve().parents[2];source=(R/'src/fire_opal_roster.c').read_text();begin=source.index('static const enum Species sFireOpalRoster[]');end=source.index('// The official save layout never expands.')
logic=source[begin:end];arr=re.search(r'sFireOpalRoster\[\] = \{(.*?)\};',logic,re.S)[1];names=re.findall(r'SPECIES_(\w+)',arr)
const=(R/'include/constants/species.h').read_text()
ids={name:int(num) for name,num in re.findall(r'SPECIES_(\w+)\s*=\s*(\d+),',const)}
rows=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text())['rows']
for j,r in enumerate(rows):ids[r['species']]=1573+j+(j>=220)
ids['CUSTOM_START']=1572;ids['CUSTOM_END']=1847;ids['FO_LEGACY_HOF_EGG_293']=1793;ids['NONE']=0
needed=set(names)|{'MINIOR_CORE_RED','MAUSHOLD_FOUR','CUSTOM_START','CUSTOM_END','NONE','FO_LEGACY_HOF_EGG_293'}
assert needed<=ids.keys()
head='#include <stdint.h>\n#include <assert.h>\n#include <stdio.h>\ntypedef uint32_t u32;typedef uint32_t bool32;\n#define TRUE 1\n#define FALSE 0\n#define FIRE_OPAL_ROSTER_ONLY 1\n#define EMERALD 1\n#define FIRE_OPAL_ROSTER_COUNT 346\n#define FIRE_OPAL_FAKEMON_COUNT 273\n#define FIRE_OPAL_BASE_OFFICIAL_ROSTER_COUNT 71\n#define ARRAY_COUNT(x) (sizeof(x)/sizeof((x)[0]))\n'
head+='enum Species {'+','.join('SPECIES_'+n+'='+str(ids[n]) for n in sorted(needed))+'};\n'
head+='enum NationalDexOrder {NATIONAL_DEX_NONE=0,NATIONAL_DEX_PECHARUNT=1025,NATIONAL_DEX_COUNT=1298,NATIONAL_DEX_HAWLUCHA=701,NATIONAL_DEX_MARACTUS=556};\n'
head+='static enum NationalDexOrder SpeciesToNationalPokedexNum(enum Species s){if(s>1572&&s<1847&&s!=1793)return (enum NationalDexOrder)(s-1573+1026-(s>1793));switch(s){\n'+''.join('case SPECIES_'+n+':return (enum NationalDexOrder)'+str(i+1)+';\n' for i,n in enumerate(names[:71]))+'case SPECIES_HAWLUCHA:return NATIONAL_DEX_HAWLUCHA;case SPECIES_MARACTUS:return NATIONAL_DEX_MARACTUS;default:return NATIONAL_DEX_NONE;}}\n'
main='''
int main(void){
 assert(ARRAY_COUNT(sFireOpalRoster)==346);
 for(u32 i=1;i<=346;i++){enum Species s=FireOpalRosterSpeciesAt(i);assert(s!=SPECIES_NONE);assert(FireOpalRosterContains(s));assert(FireOpalRosterIndexFromNational(FireOpalRosterNationalAt(i))==i);assert(FireOpalRosterSpeciesFromNational(FireOpalRosterNationalAt(i))==s);}
 assert(FireOpalRosterSpeciesAt(292)==SPECIES_HAWLUCHA&&FireOpalRosterSpeciesAt(293)==SPECIES_MARACTUS);
 for(u32 i=0;i<220;i++){assert(FireOpalRosterSpeciesAt(72+i)==1573+i);assert(FireOpalRosterIndexFromNational(1026+i)==72+i);}
 for(u32 i=220;i<273;i++){assert(FireOpalRosterSpeciesAt(74+i)==1574+i);assert(FireOpalRosterIndexFromNational(1026+i)==74+i);}
 for(u32 i=0;i<1847;i++){int expected=0;for(u32 j=0;j<346;j++)if(sFireOpalRoster[j]==i)expected=1;if(i==SPECIES_MINIOR_CORE_RED||i==SPECIES_MAUSHOLD_FOUR)expected=1;assert(FireOpalRosterContains(i)==expected);}
 for(u32 i=72;i<=1025;i++)if(i!=701&&i!=556)assert(FireOpalRosterIndexFromNational(i)==0);
 assert(FireOpalRosterSpeciesAt(0)==SPECIES_NONE&&FireOpalRosterSpeciesAt(347)==SPECIES_NONE);
 assert(FireOpalRosterIndexFromNational(0)==0&&FireOpalRosterIndexFromNational(1299)==0);
 puts("PASS 346 roster indices, all 1847 species membership candidates, stable 220 custom index mappings, original tail Hawlucha/Maractus and bounds.");return 0;
}
'''
with tempfile.TemporaryDirectory() as t:
 f=pathlib.Path(t)/'t.c';f.write_text(head+logic+main);b=f.with_suffix('');subprocess.run(['cc','-std=c11','-Wall','-Werror',str(f),'-o',str(b)],check=True);subprocess.run([str(b)],check=True)
