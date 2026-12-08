import json,sys,re
sys.path.insert(0,'.')
from known import K
SYM={'MSTT31c3d9':{0x6C:'•',0x76:'❖'},'MSTT31c3ce':{0x76:'❖'}}
BASE_SUB={'୍ର','୍ୟ','୍ୱ'}
def is_matra(s): return s in ('ା','ି','ୀ','ୁ','ୂ','ୃ','ଂ','ଁ','଼','ୋ','େ','ୈ','ୌ','ୖ')
def decode_line(line, unk):
    out=[]   # list of [str,kind]
    pre=False
    for fam,g in line:
        if isinstance(g,int) and fam in SYM and g in SYM[fam]:
            out.append([SYM[fam][g],'x']); continue
        if not isinstance(g,int):
            out.append([chr(g[1]),'x']); continue
        s=K.get(g)
        if s is None:
            s='<%02X>'%g; unk[g]=unk.get(g,0)+1; out.append([s,'base'])
            if pre: out[-1].append('E'); pre=False
            continue
        if s=='PRE_E': pre=True; continue
        if s=='REPHA':
            i=len(out)-1
            while i>=0 and out[i][1]!='base': i-=1
            out.insert(max(i,0),['ର୍','base']); continue
        if s=='AU' and out: 
            # ୌ: replace pending e-kara
            out.append(['ୌ','matra']); continue
        if s=='AI_TOP': out.append(['ୈ','matra']); continue
        if s=='ା' and (not out or out[-1][0] in (' ','।','ା','॥') or out[-1][1]=='x'):
            s='।'
        kind='matra' if is_matra(s) else 'base'
        if s==' ': kind='sp'
        if s in BASE_SUB or (s.startswith('୍') and len(s)>1) or s=='୍': kind='sub'
        if kind=='sub' and out and out[-1][0]=='ି': out.insert(len(out)-1,[s,kind])
        else: out.append([s,kind])
        # apply prebase e after the base cluster ends: handled lazily below
        if pre and kind=='base':
            out[-1].append('E')
            pre=False
    # second pass: attach 'େ' after cluster of marked base
    res=[]; i=0
    while i<len(out):
        s,k=out[i][0],out[i][1]
        res.append(s)
        if len(out[i])>2:
            j=i+1
            while j<len(out) and out[j][1]=='sub': res.append(out[j][0]); j+=1
            # following aa-kara or au mark
            if j<len(out) and out[j][0]=='ା': res.append('ୋ'); j+=1
            elif j<len(out) and out[j][0]=='ୌ': res.append('ୌ'); j+=1
            elif j<len(out) and out[j][0]=='ୈ': res.append('ୈ'); j+=1
            else: res.append('େ')
            i=j; continue
        i+=1
    t=''.join(res).replace('।।','॥').replace('ଅା','ଆ')
    return t
def decode_all():
    pg=json.load(open('pages.json')); unk={}
    pages=[]
    for p in pg:
        pages.append([decode_line([t for t in l if t[0]!='sp' or True] if False else [(('x' if f=='sp' else f),(32 if f=='sp' else g)) for f,g in l],unk) for l in p])
    return pages,unk
if __name__=='__main__':
    pages,unk=decode_all()
    json.dump(pages,open('dec.json','w'),ensure_ascii=False)
    print(sorted(unk.items(),key=lambda x:-x[1]))
    for pi in (2,3,4,10,11):
        print('--- page',pi+1); print('\n'.join(pages[pi][:14]))
