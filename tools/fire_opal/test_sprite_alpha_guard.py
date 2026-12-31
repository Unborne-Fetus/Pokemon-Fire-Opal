from PIL import Image
from sprite_alpha_guard import *
# Source palette 14 is background but index0 is actual creature pixels, including a ring's opaque pixels.
palette=[(0,0,0)]+[(i*16,i*16,i*16) for i in range(1,16)]
src=Image.new('P',(32,64),14);src.putpalette([c for v in palette for c in v]+[0]*(768-48))
ref=Image.new('RGBA',(32,32),(1,2,3,0))
for offset in (0,32):
 for y in range(10,13):
  for x in range(10,13):
   if (x,y)!=(11,11):src.putpixel((x,y+offset),0)
for y in range(10,13):
 for x in range(10,13):
  if (x,y)!=(11,11):ref.putpixel((x,y),(20,60,120,255))
bank,icon=icon_from_owner(src,ref,[palette])
validate_sprite(icon.crop((0,0,32,32)),ref)
assert icon.getpixel((10,10))!=0 and icon.getpixel((11,11))==0 and icon.getpixel((0,0))==0
assert enclosed_zero_components(icon.crop((0,0,32,32)))==[[(11,11)]]
ref.putpixel((0,0),(0,0,0,128))
try:icon_from_owner(src,ref,[palette]);raise AssertionError('Partial alpha accepted')
except ValueError:pass
ref.putpixel((0,0),(0,0,0,0));src.putpixel((0,32),1)
try:icon_from_owner(src,ref,[palette]);raise AssertionError('Distinct icon frames accepted without separate alpha')
except ValueError:pass
print('PASS body index zero restoration, nonzero background removal, legitimate enclosed hole preserved, partial alpha and wrong-frame mask rejected')
