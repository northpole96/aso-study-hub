#!/usr/bin/env python3
"""Build ga/mocks/gs-mock-4.html from the Mock 01 page and a question file.

    python3 src/tools/build_gs_mock4.py

The question file, src/tools/gs_mock4_questions.py, defines Q (first option is the right one unless "a" is set).
Options and question order are shuffled with a fixed seed, so a rebuild gives
the same paper.
"""
import json, random, re, sys, importlib.util, collections, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "ga/mocks/gs-mock-1.html")
OUT = os.path.join(ROOT, "ga/mocks/gs-mock-4.html")

QFILE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "src", "tools", "gs_mock4_questions.py")
spec = importlib.util.spec_from_file_location("qs", QFILE)
qs = importlib.util.module_from_spec(spec); spec.loader.exec_module(qs)
RAW = qs.Q
assert len(RAW) == 100, len(RAW)

rng = random.Random(2027_04)

# ---- options: shuffle where the order is free, and keep the key spread even
free = [q for q in RAW if q["a"] is None]
fixed = [q for q in RAW if q["a"] is not None]
count = collections.Counter(q["a"] for q in fixed)
slots = []
for i in range(len(free)):
    j = min(range(4), key=lambda x: (count[x], rng.random()))
    count[j] += 1; slots.append(j)
rng.shuffle(slots)
for q, pos in zip(free, slots):
    right, rest = q["o"][0], q["o"][1:]
    rng.shuffle(rest)
    rest.insert(pos, right)
    q["o"], q["a"] = rest, pos

for q in RAW:
    assert len(q["o"]) == 4 and len(set(q["o"])) == 4, q["q"]
    assert 0 <= q["a"] < 4

# ---- question order: mixed like the real paper, no two neighbours on one topic
def ok(order):
    return all(order[i]["s"] != order[i + 1]["s"] for i in range(len(order) - 1))
def build_order():
    pools = collections.defaultdict(list)
    for q in RAW:
        pools[q["s"]].append(q)
    for v in pools.values():
        rng.shuffle(v)
    out, prev = [], None
    while any(pools.values()):
        left = sum(len(v) for v in pools.values())
        cands = [t for t, v in pools.items() if v and t != prev]
        if not cands:
            return None
        big = [t for t in cands if len(pools[t]) * 2 > left]
        if big:
            t = big[0]
        else:
            t = rng.choices(cands, weights=[len(pools[c]) for c in cands])[0]
        if not out:  # the first question: plain single-answer, no news
            firsts = [q for q in pools[t] if q["k"] == "one" and not q["n"]]
            if not firsts:
                continue
            q = firsts[0]; pools[t].remove(q)
        else:
            q = pools[t].pop()
        out.append(q); prev = t
    return out
for _ in range(2000):
    order = build_order()
    if order and ok(order):
        break
else:
    raise SystemExit("no order found")

Qout = [dict(s=q["s"], q=q["q"], o=q["o"], a=q["a"], e=q["e"], k=q["k"], n=q["n"], c=q["c"]) for q in order]
by = collections.Counter(q["s"] for q in Qout)
print("topics:", dict(by))
print("kinds:", dict(collections.Counter(q["k"] for q in Qout)))
print("key spread:", sorted(collections.Counter(q["a"] for q in Qout).items()))
print("news:", sum(q["n"] for q in Qout), "check:", sum(q["c"] for q in Qout))

s = open(SRC, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:60], s.count(old))
    s = s.replace(old, new)

# ---- questions
i = s.index("var Q = ["); j = s.index("];\n(function(){", i)
s = s[:i] + "var Q = " + json.dumps(Qout, ensure_ascii=False) + s[j + 1:]

# ---- names
rep("<title>ASO GS Mock 2027</title>", "<title>ASO GS Mock 04</title>")
rep("General Studies Paper I · Mock 01", "General Studies Paper I · Mock 04")
rep('var SK="aso-gs-mock-2027-1";', 'var SK="aso-gs-mock-2027-4";')
rep("<h1>GS Mock 2027</h1>", "<h1>GS Mock 04</h1>")
rep('<p class="tag">100 questions built from the<br><b>2018, 2021 and 2025</b> ASO papers<br>and the news of 2026.</p>',
    '<p class="tag">100 more of the<br><b>most likely</b> questions<br>for January 2027.</p>')

# ---- intro
a = s.index('<p class="lead dropcap">'); b = s.index('<div class="rules">')
s = s[:a] + (
 '<p class="lead dropcap">This is the third "most likely" paper, made the same way as Mock 02 and Mock 03. Every question is a topic family the examiner keeps coming back to, asked from the side that has not been asked yet. '
 'In 2025 the Uniform Civil Code was a wrong option in the Directive Principles question; here you are asked which Article it is. The 2025 paper asked who is NOT on the NHRC panel; here you are asked who is NOT on the Lokpal panel. '
 'In 2025 the Earth Day theme of 2024 was asked; here you are asked 2025.</p>\n'
 '<p class="lead" style="margin-top:14px">The news questions copy the 2025 kinds: exercises and operations, new leaders, hosts of summits, themes of days, and which body sits where. '
 'None of the 100 questions repeats one from GS Mock 01, 02, 03, the Defence mock or the two older GA tests. '
 'Every answer says which past question it grew from and what else to learn in that family.</p>\n')+ s[b:]

rep("<div><b>Tags</b>", '<div><b>After the test</b><span>Press “Copy answers” on the result page and paste the report into the chat. Claude will build a redo set from what you got wrong or skipped.</span></div>\n<div><b>Tags</b>')

# ---- blueprint
a = s.index('<ol class="bp">'); b = s.index("</ol>", a) + 5
rows = [("Polity", "17 in 2025; the biggest block"),
        ("Modern History", "15 in 2025"),
        ("Defence", "10 to 12 each year; half is news"),
        ("Environment", "9 in 2021 and in 2025"),
        ("Economy", "planning, poverty, inflation"),
        ("Governance", "bodies, committees, years"),
        ("Odisha", "rivers, hills, minerals, history"),
        ("Institutions", "who hosts, who publishes"),
        ("General News", "days, lists, new leaders"),
        ("World Geography", "steady 5 or 6"),
        ("India Geography", "passes, borders, monsoon"),
        ("Science & Tech", "space and everyday science")]
assert sum(by[k] for k, _ in rows) == 100
bp = '<ol class="bp">' + "".join(
    '<li><span class="n">%02d</span><span>%s</span><span class="dots"></span><span class="c">%s</span></li>' % (by[k], k.replace("&", "&amp;"), c)
    for k, c in rows) + "</ol>"
s = s[:a] + bp + s[b:]
a = s.index('<p class="src" style="margin-top:14px">The weights'); b = s.index("</p>", a) + 4
s = s[:a] + ('<p class="src" style="margin-top:14px">The weights follow the official syllabus, topics (a) to (j), and the 2025 paper most closely. '
             'The news is taken mostly from 2025 to October 2026, because the 2025 paper (held in November) asked the news of January to May.</p>') + s[b:]

# ---- result page: copy-answers box
rep('<div class="sec" id="r-sec"></div>',
    '<div class="send">\n<h3>Send your answers to Claude</h3>\n'
    '<p>Copy this report and paste it into the chat. It lists every wrong and skipped question with your choice and the right answer, so the next mock can bring those back.</p>\n'
    '<div class="btns"><button class="btn pri" id="b-copy">Copy answers</button><span class="cmsg" id="copy-msg" aria-live="polite"></span></div>\n'
    '<textarea id="r-copy" readonly rows="9" aria-label="Answer report"></textarea>\n</div>\n'
    '<div class="sec" id="r-sec"></div>')
rep("</style>",
    ".send{margin-top:24px;border:1px dashed var(--rule);padding:16px 16px 14px;background-color:var(--paper);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:10px 10px}\n"
    ".send h3{font-family:var(--f-mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue);font-weight:400}\n"
    ".send p{margin-top:8px;font-size:1rem;line-height:1.55}\n"
    ".send .btns{margin-top:12px;align-items:center}\n"
    ".send .cmsg{font-family:var(--f-mono);font-size:11px;letter-spacing:.04em;color:var(--ok)}\n"
    ".send textarea{display:block;width:100%;box-sizing:border-box;margin-top:12px;font-family:var(--f-mono);font-size:12px;line-height:1.5;border:1px solid var(--rule);background:var(--paper);color:var(--fg);padding:10px;resize:vertical;white-space:pre-wrap;overflow-wrap:anywhere}\n"
    "</style>")
for v in ("--rule", "--paper", "--grid", "--f-mono", "--blue", "--ok", "--fg"):
    assert re.search(re.escape(v) + r"\s*:", s), "missing css var " + v

rep("st.done=true; save();", "st.done=true; st.timeUp=!!timeUp; st.at=Date.now(); save();")
rep('var order=["Polity","Modern History","Defence","Environment","Economy","Odisha","Governance","World Geography","India Geography","Institutions","Science & Tech","General News"];',
    'var order=' + json.dumps([k for k, _ in rows]) + ';')
rep('    review("all"); show("s-result");\n  }',
    '    $("r-copy").value=report(r,w,s,net,by,order); $("copy-msg").textContent="";\n'
    '    review("all"); show("s-result");\n  }\n'
    '  function one(i){ return String(Q[i].q).replace(/\\s*\\n\\s*/g," / ").replace(/\\s+/g," ").trim(); }\n'
    '  function report(r,w,s,net,by,order){\n'
    '    var d=new Date(st.at||Date.now()), out=[];\n'
    '    out.push("ASO GS MOCK 04 — MY ANSWERS");\n'
    '    out.push((st.mode==="exam"?"Exam mode":"Practice mode")+(st.timeUp?" (time ran out)":"")+" · "+d.toLocaleDateString("en-IN",{day:"numeric",month:"short",year:"numeric"}));\n'
    '    out.push("Net "+net.toFixed(2)+" / 100 · Right "+r+" · Wrong "+w+" · Skipped "+s);\n'
    '    out.push("Please make the next GS mock from my wrong and skipped questions.");\n'
    '    out.push("");\n'
    '    out.push("BY TOPIC (right / wrong / skipped of total)");\n'
    '    order.forEach(function(k){ var b=by[k]; if(b) out.push("- "+k+": "+b.r+" / "+b.w+" / "+b.s+" of "+b.t); });\n'
    '    var W=[],S=[],M=[],RR=[];\n'
    '    Q.forEach(function(q,i){ var a=st.ans[i]; if(a<0) S.push(i); else if(a!==q.a) W.push(i); else { RR.push(i+1); if(st.mark[i]) M.push(i); } });\n'
    '    function line(i,withPick){ var q=Q[i], a=st.ans[i], h="Q"+(i+1)+" ["+q.s+"]";\n'
    '      if(withPick) h+=" — I chose ("+L[a]+") "+q.o[a]+"; answer ("+L[q.a]+") "+q.o[q.a];\n'
    '      else h+=" — answer ("+L[q.a]+") "+q.o[q.a];\n'
    '      return h+"\\n   "+one(i); }\n'
    '    out.push(""); out.push("WRONG ("+W.length+")"); W.forEach(function(i){ out.push(line(i,true)); });\n'
    '    out.push(""); out.push("SKIPPED ("+S.length+")"); S.forEach(function(i){ out.push(line(i,false)); });\n'
    '    if(M.length){ out.push(""); out.push("RIGHT BUT MARKED FOR REVIEW — maybe guessed ("+M.length+")"); M.forEach(function(i){ out.push(line(i,false)); }); }\n'
    '    out.push(""); out.push("RIGHT ("+RR.length+"): "+(RR.join(", ")||"none"));\n'
    '    return out.join("\\n");\n'
    '  }\n'
    '  $("b-copy").onclick=function(){\n'
    '    var t=$("r-copy"), msg=$("copy-msg"), txt=t.value;\n'
    '    function fallback(){ t.focus(); t.select(); t.setSelectionRange(0,txt.length); var ok=false; try{ ok=document.execCommand("copy"); }catch(e){}\n'
    '      msg.textContent = ok ? "Copied. Paste it into the chat." : "Your browser blocked copying. The text below is selected: copy it by hand."; }\n'
    '    if(navigator.clipboard && navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(function(){ msg.textContent="Copied. Paste it into the chat."; }, fallback); }\n'
    '    else fallback();\n'
    '  };')

# ---- footer
a = s.index("<footer>"); b = s.index("</footer>") + 9
s = s[:a] + ("<footer>OPSC ASO 2027 · GS Mock 04 · built 21 Nov 2026 from the official syllabus and the 2018, 2021 and 2025 GA papers. "
             "2026 facts come from the Current Affairs 2026 manual. Questions tagged Check rest on news reports: confirm them before the exam.</footer>") + s[b:]

assert "aso-gs-mock-2027-1" not in s and "Paper I · Mock 01" not in s and "<h1>GS Mock 2027</h1>" not in s and "MOCK 01" not in s
open(OUT, "w", encoding="utf-8").write(s)
print("wrote", OUT, len(s))
