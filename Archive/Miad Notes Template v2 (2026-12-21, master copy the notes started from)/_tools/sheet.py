import sys
from PIL import Image
names=sys.argv[2:];out=sys.argv[1]
ims=[Image.open(f"Figures/{n}.png") for n in names]
w=max(i.width for i in ims);h=sum(i.height for i in ims)+10*len(ims)
s=Image.new('RGB',(w,h),'#dddddd');y=0
for i in ims: s.paste(i,(0,y));y+=i.height+10
s.save(out)
