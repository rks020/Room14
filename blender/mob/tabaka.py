import sys,os
from PIL import Image,ImageDraw
D=os.path.expanduser('~/Desktop/apps/fear-oyun/blender/kontrol/mob/'); a=sys.argv[2:] or sorted(f[:-4] for f in os.listdir(D) if f.endswith('.png')); W=8; w=236
C=Image.new('RGB',(W*w,-(-len(a)//W)*w)); d=ImageDraw.Draw(C)
for i,n in enumerate(a): C.paste(Image.open(D+n+'.png').convert('RGB').resize((w,w),1),(i%W*w,i//W*w)); d.text((i%W*w+4,i//W*w+3),n,fill='yellow')
C.save(sys.argv[1])
