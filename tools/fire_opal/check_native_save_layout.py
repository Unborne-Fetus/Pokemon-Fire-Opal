"""Compare exact native ARM SaveBlock size and offsets against clean strict-71
source tree, sharing only unchanged generated map headers from current build.
usage: python check_native_save_layout.py /strict71-source /path/arm-none-eabi-gcc
"""
import pathlib,subprocess,tempfile,sys,re
R=pathlib.Path(__file__).resolve().parents[2]
base,cc=map(pathlib.Path,sys.argv[1:]);nm=cc.with_name('arm-none-eabi-nm')
def layout(inc,temp,key):
 f=pathlib.Path(temp)/(key+'.o')
 subprocess.run([str(cc),'-mthumb','-mthumb-interwork','-march=armv4t','-mabi=apcs-gnu','-std=gnu17','-DMODERN=1','-DTESTING=0','-DEMERALD','-iquote',str(inc),'-iquote',str(R/'include'),'-iquote',str(R/'include/constants'),'-c',str(R/'tools/fire_opal/save_layout_probe.c'),'-o',str(f)],check=True)
 out=subprocess.check_output([str(nm),'-S','--size-sort',str(f)],text=True)
 return {line.split()[3]:int(line.split()[1],16) for line in out.splitlines() if len(line.split())==4}
with tempfile.TemporaryDirectory() as tmp:
 old=layout(base/'include',tmp,'old');new=layout(R/'include',tmp,'new')
assert len(old)==len(new)==12 and old==new,(old,new)
assert new['official_dex_flags']==129
for key,value in sorted(new.items()):print(key,hex(value-1 if key.startswith('offset_') else value))
print('PASS exact native ARM SaveBlock1/2/3 sizes, 129-byte official flag widths and all selected offsets identical.')
