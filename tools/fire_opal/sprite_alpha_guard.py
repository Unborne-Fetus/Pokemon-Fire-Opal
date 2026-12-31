"""Fire Opal art-import alpha contract. No guessing from RGB background color."""
from PIL import Image
from collections import Counter, deque
def binary_alpha(image):
 im=image.convert('RGBA');alpha=[p[3] for p in im.getdata()]
 if set(alpha)-{0,255}:raise ValueError('Sprite alpha is not binary (0/255)')
 return [p==255 for p in alpha]
def indexed_mask(image):
 if image.mode!='P' or max(image.getdata())>=16:raise ValueError('Expected 4bpp indexed art')
 return [p!=0 for p in image.getdata()]
def validate_sprite(indexed, reference):
 if indexed.size!=reference.size:raise ValueError('Sprite and alpha reference size mismatch')
 if indexed_mask(indexed)!=binary_alpha(reference):raise ValueError('Index 0 mask differs from owner alpha reference')
def icon_from_owner(indexed,reference,palettes):
 if indexed.mode!='P' or indexed.size!=(32,64) or reference.size!=(32,32):raise ValueError('Wrong icon sheet dimensions')
 raw=list(indexed.getdata())
 if raw[:1024]!=raw[1024:]:raise ValueError('Two distinct icon frames require two separate alpha reference frames')
 mask=binary_alpha(reference)*2
 rawpal=indexed.getpalette()
 dist=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))
 rgb=[tuple(rawpal[3*j:3*j+3]) for j in raw]
 # Score only actual creature pixels, not the source palette's background index.
 choices=[]
 for b,pal in enumerate(palettes):
  if len(pal)!=16:raise ValueError('Wrong palette capacity')
  mapped=[min(range(1,16),key=lambda j:dist(c,pal[j])) if visible else 0 for c,visible in zip(rgb,mask)]
  score=sum(dist(c,pal[j]) for c,j in zip(rgb,mapped) if j)
  choices.append((score,b,mapped))
 _,b,mapped=min(choices,key=lambda x:(x[0],x[1]))
 im=Image.new('P',(32,64));im.putpalette([v for c in palettes[b] for v in c]+[0]*(768-48));im.putdata(mapped)
 if indexed_mask(im)!=mask:raise AssertionError('Importer created an illegal mask')
 return b,im
def enclosed_zero_components(indexed):
 """Flag candidates for review only; do not fill legitimate holes automatically."""
 w,h=indexed.size;p=list(indexed.getdata());seen=set();results=[]
 for i,v in enumerate(p):
  if v or i in seen:continue
  q=deque([i]);seen.add(i);pixels=[];border=False
  while q:
   j=q.popleft();x,y=j%w,j//w;pixels.append((x,y))
   border|=x in (0,w-1) or y in (0,h-1)
   for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
    xx,yy=x+dx,y+dy;k=yy*w+xx
    if 0<=xx<w and 0<=yy<h and p[k]==0 and k not in seen:q.append(k);seen.add(k)
  if not border:results.append(pixels)
 return results
