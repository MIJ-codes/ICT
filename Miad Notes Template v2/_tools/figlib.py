# Drawing helpers for figures. save(name,W,H) writes SVG, PDF and PNG into Figures/ (name may include a subfolder, e.g. 'ch1/01_map').
import subprocess,math,sys,os,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')
S=tempfile.gettempdir().replace('\\','/')+'/miadnotes/';os.makedirs(S,exist_ok=True)
OUT=HERE+'/../Figures'
OR,GR,PU,BL,IN,GY,RD='#ef7d1a','#16a06a','#9257d6','#2f7fd0','#2b3943','#b9c3cc','#dd3b4b'
o=[]
def T(x,y,s,z=19,c=IN,a='middle',b='bold'): o.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, Verdana, Arial" font-size="{z}" font-weight="{b}" fill="{c}" text-anchor="{a}">{s}</text>')
def P(pts,c,w=3.4): o.append('<path d="M'+' L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def coil(x1,x2,y,n,up,c):
    r=(x2-x1)/n/2;s=1 if up else 0
    o.append(f'<path d="M{x1} {y}'+''.join(f' a{r} {r*1.15} 0 0 {s} {2*r} 0' for _ in range(n))+f'" fill="none" stroke="{c}" stroke-width="3.6" stroke-linejoin="round"/>')
def AR(x1,y1,x2,y2,c,w=5,h=15):
    L=math.hypot(x2-x1,y2-y1);u,v=(x2-x1)/L,(y2-y1)/L;bx,by=x2-u*h,y2-v*h
    P([(x1,y1),(bx,by)],c,w);k=h*.62;o.append(f'<path d="M{x2} {y2} L{bx-v*k} {by+u*k} L{bx+v*k} {by-u*k} Z" fill="{c}"/>')
def N(x,y,n,c=IN): o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>');T(x,y+7,n,19,'white')
def box(x,y,w,h,f,s): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{f}" stroke="{s}" stroke-width="2.4"/>')

def save(name,W,H,bg='white'):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>'+''.join(o)+'</svg>'
    f=OUT+'/'+name;os.makedirs(os.path.dirname(f),exist_ok=True);open(f+'.svg','w',encoding='utf-8').write(svg)
    open(S+'hy.html','w',encoding='utf-8').write(f'<meta charset="utf-8"><style>@page{{size:{W}px {H}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>'+svg)
    subprocess.run(['C:/Program Files/Google/Chrome/Application/chrome.exe','--headless','--disable-gpu','--no-pdf-header-footer','--user-data-dir='+S+'chrome','--print-to-pdf='+f+'.pdf','file:///'+S+'hy.html'],capture_output=True,timeout=90)
    import pymupdf
    D=pymupdf.open(f+'.pdf');print(name,len(D),D[0].rect);D[0].get_pixmap(dpi=144).save(f+'.png');o.clear()


LG='#8996a1';LO,LB_,LGn,LP,LR,LY='#fff1e2','#eaf4fd','#e6f7ef','#f3eafd','#fdecee','#fff8dc'
def circ(x,y,r,f,s,w=2.6): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>')
def dash(pts,c,w=3): o.append('<path d="M'+' L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="9 7"/>')
def rect(x,y,w,h,f,s,r=10,sw=2.4): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def B(x,y,w,h,f,s,*lines,z=19,c=IN):
    rect(x,y,w,h,f,s);n=len(lines);g=z*1.22
    for i,l in enumerate(lines): T(x+w/2,y+h/2+z*.36+(i-(n-1)/2)*g,l,z if i==0 or len(lines)<3 else z,c)
def phone(x,y,k,c):
    o.append(f'<g transform="translate({x} {y}) scale({k})"><path d="M-24 -4 Q-24 -20 0 -20 Q24 -20 24 -4 L12 -4 L10 -11 H-10 L-12 -4 Z" fill="{c}"/><path d="M-11 -7 H11 L21 16 H-21 Z" fill="{c}"/><circle cx="0" cy="5" r="6" fill="white"/></g>')
def G(ox,oy=0): o.append(f'<g transform="translate({ox} {oy})">')
def E_(): o.append('</g>')
