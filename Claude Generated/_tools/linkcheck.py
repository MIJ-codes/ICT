# python linkcheck.py New_Book.pdf ...: counts links, broken links, links without hover text
import pymupdf,re,sys
for fn in sys.argv[1:]:
    d=pymupdf.open(fn);nd=d.resolve_names();n=bad=nt=0;qa=set()
    for i,p in enumerate(d):
        for x in re.findall(r'(\d+) 0 R',d.xref_get_key(p.xref,'Annots')[1]):
            x=int(x);g=re.search(r'/D \((.*?)\)',d.xref_object(x))
            if not g: continue
            n+=1; bad+=g[1].replace('\\','') not in nd
            tu=d.xref_get_key(x,'TU'); nt+=tu[0]=='null'
            if 'questionanswer' in g[1]: qa.add((i,tu[1]))
    print(fn,len(d),'pages',n,'links, broken',bad,'no hover',nt)
