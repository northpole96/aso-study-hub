"""Builds pyq/analysis.html: for every paper (GA, Reasoning, Maths, English, Odia) how many past questions came
from each topic and each family in every year. Data: the aso-mock skill's tagged PYQs and family maps
(Reasoning 2015 is tagged by hand in src/tools/build_pyq_bank.py, T15). Run: python3 src/tools/build_analysis_page.py"""
import sys, re, json, collections, importlib
sys.path.insert(0, '.claude/skills/aso-mock/scripts'); sys.path.insert(0, '.claude/skills/aso-mock')
import pyq
sys.path.insert(0, 'src/tools'); import pyq2015 as P15; import analysis_odia as AO

# Reasoning 2015 tags (topic, family) from the PYQ bank builder
src = open('src/tools/build_pyq_bank.py', encoding='utf8').read()
a = src.index('T15 = {}'); b = src.index('assert sorted(T15)')
ns = {}; exec(src[a:b], ns); T15 = ns['T15']

PAPERS = [
    ('ga', 'General Awareness', 'Paper I', 100),
    ('reasoning', 'Reasoning', 'Paper II (A)', 50),
    ('maths', 'Maths', 'Paper II (B)', 50),
    ('english', 'English', 'Paper III (A)', 100),
    ('odia', 'Odia', 'Paper III (B)', 100),
]
STYLE = {'one': 'Single answer', 'stmt': 'Statements', 'match': 'Match the following', 'not': 'NOT / except', 'order': 'Put in order', 'fig': 'Figure question'}
KIND = {'static': 'Static', 'news': 'Current news', 'day': 'Days and themes', 'verbal': 'Text', 'nonverbal': 'Figure'}
# the questions themselves come from pyq/pyq-data.js (shared with the PYQ Bank); counts must agree with it
dj = open('pyq/pyq-data.js', encoding='utf8').read()
dec = json.JSONDecoder(); k = dj.index('=') + 1
_, e = dec.raw_decode(dj[k:]); k += e
BANK, _ = dec.raw_decode(dj[k + 3:])
BP = {'ga': 'ga', 'reasoning': 're', 'maths': 'ma', 'english': 'en', 'odia': 'od'}
out = []
for key, name, paper, size in PAPERS:
    rows = [dict(r) for r in pyq.load(key)]
    mp = importlib.import_module('data.map_' + key)
    if key == 'reasoning':
        for n in range(1, 51):
            t, f = T15[n]; rows.append(dict(y=2015, q=n, topic=t, family=f, style='fig' if n >= 31 else 'one', kind='nonverbal' if n >= 31 else 'verbal'))
    if key in ('ga', 'english'):   # 2015 from the Udyam books (tags in src/tools/pyq2015.py)
        tg = P15.GA if key == 'ga' else P15.EN
        for n in range(1, 101):
            t, f = tg[n]; rows.append(dict(y=2015, q=n, topic=t, family=t + '.' + f, style='one', kind='static'))
    years = sorted({r['y'] for r in rows})
    excl = set(getattr(mp, 'EXCLUDE', []))
    cnt = collections.defaultdict(lambda: collections.Counter())
    for r in rows: cnt[r['family']][r['y']] += 1
    fam = []
    for f, (t, tier, *rest) in mp.FAMILIES.items():
        c = cnt.get(f, {})
        fam.append(dict(f=f, t=t, tier=tier, y=[c.get(y, 0) for y in years], n=rest[0] if rest else ''))
    for f in cnt:
        if f not in mp.FAMILIES: fam.append(dict(f=f, t=f.split('.')[0], tier='?', y=[cnt[f].get(y, 0) for y in years], n=''))
    topics = []
    for t, lab in mp.LABEL.items():
        yy = [sum(1 for r in rows if r['topic'] == t and r['y'] == y) for y in years]
        topics.append(dict(id=t, name=lab, y=yy, out=t in excl))
    def dist(field, names):
        vals = collections.Counter((r[field], r['y']) for r in rows)
        ks = sorted({k for k, _ in vals})
        if len(ks) < 2: return []
        return [dict(name=names.get(k, k), y=[vals.get((k, y), 0) for y in years]) for k in ks]
    mix = []
    if dist('style', STYLE): mix.append(dict(title='Question styles', rows=sorted(dist('style', STYLE), key=lambda d: -sum(d['y']))))
    if dist('kind', KIND): mix.append(dict(title='Static, news and days' if key == 'ga' else 'Text and figure questions', rows=sorted(dist('kind', KIND), key=lambda d: -sum(d['y']))))
    sizes = [sum(1 for r in rows if r['y'] == y) for y in years]
    assert all(topics and sum(t['y'][i] for t in topics) == sizes[i] for i in range(len(years))), (key, sizes)
    assert sum(sum(f['y']) for f in fam) == len(rows), key
    bc = collections.Counter((d['y'], d['t'].split(':')[1], d['f']) for d in BANK if d['p'] == BP[key])
    mc = collections.Counter((r['y'], r['topic'], r['family'].split('.', 1)[1]) for r in rows)
    assert bc == mc, (key, list((bc - mc).items())[:5], list((mc - bc).items())[:5])
    out.append(dict(id=key, bp=BP[key], name=name, paper=paper, years=years, sizes=sizes, topics=topics, fam=fam, mix=mix, total=len(rows)))
    if key == 'odia':   # the Odia tab is written in Odia (digits stay): names, groups, notes, strings
        ids = [t['id'] for t in topics]
        assert sorted(sum((g[1] for g in AO.GROUPS), [])) == sorted(ids), 'groups must cover every topic once'
        assert set(AO.TN) == set(ids), 'every topic needs an Odia name'
        assert set(AO.FAM) == {f['f'] for f in fam}, ('every family needs an Odia name', set(AO.FAM) ^ {f['f'] for f in fam})
        for t, subs in AO.SUB.items():
            assert sorted(sum((s[1] for s in subs), [])) == sorted(f['f'] for f in fam if f['t'] == t), t
        out[-1]['od'] = dict(s=AO.S, tn=AO.TN, tabs=AO.TABS, tl=AO.TL, tier=AO.TIER,
                             groups=[dict(name=n, t=ts) for n, ts in AO.GROUPS],
                             sub={t: [dict(name=n, f=fs) for n, fs in v] for t, v in AO.SUB.items()},
                             fn={f: v[0] for f, v in AO.FAM.items()}, nt={f: v[1] for f, v in AO.FAM.items()},
                             tr=[[a, b] for a, b in sorted(AO.NOTES.items(), key=lambda kv: -len(kv[0]))])
        import re as _re   # every English review note in an Odia answer must be translated
        for d in BANK:
            if d['p'] != 'od': continue
            w = d.get('w') or ''
            for a, b in out[-1]['od']['tr']: w = w.replace(a, b)
            left = [x for x in _re.findall(r'[A-Za-z\u1E00-\u1EFF]{2,}', w) if x not in AO.KEEP]
            assert not left, (d['y'], d['q'], left, w[-200:])
    print(key, years, sizes, len(topics), len(fam))
tpl = open('src/tools/analysis_template.html', encoding='utf8').read()
html = tpl.replace('__DATA__', json.dumps(out, ensure_ascii=False, separators=(',', ':')))
open('pyq/analysis.html', 'w', encoding='utf8').write(html)
print(len(html))
