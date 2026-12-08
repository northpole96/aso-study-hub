import pypdf, json, statistics
from pypdf.generic import ContentStream
P='/Users/v8/Downloads/78 - OD_ODIA_ODIYAGRAMMAR_CLASS9_TERM1.pdf'
r=pypdf.PdfReader(P)
def num(x): return float(x)
out=[]
for pi,p in enumerate(r.pages):
    fonts={}
    for k,v in p['/Resources'].get('/Font',{}).items():
        v=v.get_object(); enc=v.get('/Encoding'); m={}
        if hasattr(enc,'get') and '/Differences' in enc:
            code=0
            for it in enc['/Differences']:
                if type(it).__name__=='NumberObject': code=int(it)
                else: m[code]=str(it); code+=1
        fam=str(v['/BaseFont']).split('+')[-1]
        fc=int(v.get('/FirstChar',0)); W=[float(w) for w in v.get('/Widths',[])]
        fonts[k]=(fam,m,fc,W)
    cs=ContentStream(p.get_contents(),r)
    runs=[]; cur=None; tm=[1,0,0,1,0,0]; lm=list(tm); fsz=1.0
    def width(font,code):
        fam,m,fc,W=font
        i=code-fc
        return (W[i] if 0<=i<len(W) else 500)/1000.0
    for ops,op in cs.operations:
        o=op.decode() if isinstance(op,bytes) else op
        if o=='Tf': cur=fonts.get(ops[0]); fsz=num(ops[1])
        elif o=='Tm': tm=[num(x) for x in ops]; lm=list(tm)
        elif o in('Td','TD'):
            tx,ty=num(ops[0]),num(ops[1])
            lm[4]+=tx*lm[0]+ty*lm[2]; lm[5]+=tx*lm[1]+ty*lm[3]; tm=list(lm)
        elif o=='T*': lm[5]-=1.75*lm[3]; tm=list(lm)
        elif o in('Tj','TJ') and cur:
            fam,m,fc,W=cur; items=[ops[0]] if o=='Tj' else ops[0]
            toks=[]; adv=0.0; size=fsz*tm[0]
            for it in items:
                tn=type(it).__name__
                if tn in('TextStringObject','ByteStringObject') or isinstance(it,(bytes,bytearray)):
                    b=it.original_bytes if hasattr(it,'original_bytes') else (it if isinstance(it,(bytes,bytearray)) else bytes(it,'latin-1'))
                    for c in b:
                        g=m.get(c)
                        if g and g.startswith('/G'): toks.append((fam,int(g[2:],16)))
                        else: toks.append((fam,('raw',c)))
                        adv+=width(cur,c)*size
                else:
                    n=num(it)
                    adv-=n/1000.0*size
                    if n<-250:
                        k=max(1,round((-n/1000.0*size)/7.0)); toks+= [(fam,32)]*k
            runs.append(dict(x=tm[4],y=tm[5],size=size,toks=toks,adv=adv,fam=fam))
    out.append(runs)
json.dump(out,open('runs.json','w'))
sz={}
for rs in out:
    for r_ in rs: sz[round(r_['size'],1)]=sz.get(round(r_['size'],1),0)+len(r_['toks'])
print(sorted(sz.items(),key=lambda x:-x[1])[:12])
