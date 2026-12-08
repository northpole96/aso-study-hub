import json,sys,statistics
sys.path.insert(0,'.')
import dec
runs=json.load(open('runs.json'))
COLW=7.0
allx=[r['x'] for rs in runs for r in rs if r['toks'] and r['size']<=16.5]
xmin=min(allx)
def page_lines(rs):
    rs=[r for r in rs if r['toks']]
    rs.sort(key=lambda r:(-round(r['y']/3),r['x']))
    lines=[]
    for r in rs:
        if lines and abs(lines[-1]['y']-r['y'])<=3.0: lines[-1]['runs'].append(r)
        else: lines.append(dict(y=r['y'],runs=[r]))
    return lines
def render(lines):
    ys=[lines[i]['y']-lines[i+1]['y'] for i in range(len(lines)-1) if 0<lines[i]['y']-lines[i+1]['y']<60]
    med=statistics.median(ys) if ys else 28
    out=[]; prev=None
    for L in lines:
        L['runs'].sort(key=lambda r:r['x'])
        toks=[]; col=0; prevr=None
        first=L['runs'][0]
        lead=max(0,round((first['x']-xmin)/COLW))
        toks+= [('x',32)]*lead
        for r in L['runs']:
            if prevr is not None:
                gap=r['x']-(prevr['x']+prevr['adv'])
                if gap>1.2*max(r['size'],1): toks+=[('x',32)]*round(gap/COLW)
            toks+=[(f,g) for f,g in r['toks']]; prevr=r
        u={}
        t=dec.decode_line(toks,u)
        import re
        t=re.sub(r' +(?=[ାିୀୁୂୃେୈୋୌଂଁଃ]|୍)','',t)
        if prev is not None and (prev-L['y'])>1.45*med: out.append('')
        out.append(t.rstrip()); prev=L['y']
    return out
if __name__=='__main__':
    res=[]
    for pi,rs in enumerate(runs,1):
        res.append(f'===== PDF page {pi} =====')
        res+=render(page_lines(rs)); res.append('')
    open('/Users/v8/Desktop/ASO/src/pyq/BSE-Odisha-Class9-Odia-Grammar-layout.txt','w').write('\n'.join(res))
    for pi in map(int,sys.argv[1:]):
        print('\n'.join(render(page_lines(runs[pi-1]))))
