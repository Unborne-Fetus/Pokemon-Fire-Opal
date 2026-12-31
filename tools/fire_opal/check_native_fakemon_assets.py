"""Verify owner art through actual native gbagfx output, without playing a ROM."""
import pathlib,json,struct
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2];sroot=R/'graphics/pokemon/fire_opal';broot=R/'build/assets/graphics/pokemon/fire_opal'
rows=json.loads((R/'tools/fire_opal/fakemon_registry.json').read_text())['rows']
def packed(im,macro_width=0,macro_height=0):
 # GBA 4bpp tiles: low nibble left pixel, one tile 8x8. For overworld
 # converter -mwidth4/-mheight4 emits each 32x32 sprite's tiles contiguously.
 w,h=im.size;mw=macro_width or w//8;mh=macro_height or h//8;out=bytearray()
 for by in range(0,h//8,mh):
  for bx in range(0,w//8,mw):
   for ty in range(by,by+mh):
    for tx in range(bx,bx+mw):
     for y in range(8):
      for x in range(0,8,2):
       a=im.getpixel((tx*8+x,ty*8+y));b=im.getpixel((tx*8+x+1,ty*8+y))
       assert 0<=a<16 and 0<=b<16;out.append(a|(b<<4))
 return bytes(out)
count=0
for r in rows:
 s=sroot/r['species'].lower();b=broot/r['species'].lower()
 for f,raw,sz,mw,mh in [('anim_front.png','anim_front.png.4bpp',4096,0,0),('back.png','back.png.4bpp',2048,0,0),('icon.png','icon.png.4bpp',1024,0,0),('overworld.png','overworld.png_mwidth_4__mheight_4.4bpp',3072,4,4)]:
  out=(b/raw).read_bytes();assert len(out)==sz
  assert packed(Image.open(s/f),mw,mh)==out,(r['rank'],f)
  count+=1
 for f in ('normal.pal','shiny.pal'):
  # Palette output must represent the owner's precise colors rounded to native RGB555.
  out=(b/(f+'.gbapal')).read_bytes();assert len(out)==32
  expected=[tuple(map(int,l.split())) for l in (s/f).read_text().splitlines()[3:]]
  expect=struct.pack('<16H',*( (r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in expected ))
  assert out==expect,(r['rank'],f)
  count+=1
 assert (b/'footprint.png.1bpp').stat().st_size==32;count+=1
assert count==7*len(rows)
print(f'PASS {count} actual native graphics outputs; {4*len(rows)} tile graphics byte-exact, {2*len(rows)} RGB555 palettes source-exact, {len(rows)} footprint sizes exact.')
