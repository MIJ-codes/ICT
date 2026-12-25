# python pages.py <pdf> <first page> <how many> <columns> <out.png>: one picture of several pages
import pymupdf,sys
from PIL import Image
f,a,n,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
d=pymupdf.open(f);ims=[]
for i in range(a-1,a-1+n):
    x=d[i].get_pixmap(dpi=90);ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
w,h=ims[0].size;s=Image.new('RGB',(w*c,h*((n+c-1)//c)))
for k,m in enumerate(ims): s.paste(m,(k%c*w,k//c*h))
s.save(sys.argv[5])
