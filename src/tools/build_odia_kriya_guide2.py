"""Odia Kriya + Kala guide, written in Odia, documentation-style page (not the blue-white manual look; user, 9 Dec 2026).

Source text: src/guide/odia-kriya-2.txt   Output: odia/guides/kriya-kala-guide.html
Question cards come from pyq-json/odia.json. Run from the ASO folder:
    python3 src/tools/build_odia_kriya_guide2.py

Markup:
  #CH id | title | eyebrow        new chapter (section)
  ##heading                        sub-heading
  @OVERVIEW                        the chapter table with question counts (made from the chips)
  >NOTE:t / >WARN:t / >TIP:t / >KEY:t   callout; its body runs to the next blank line
  >CHECKS  then  ?? question||answer   self-check list (tap to open)
  >Q 2021 71                       full past question card with options, answer marked
  |a|b|  tables (second row |---|)   - list   `formula line`
  inline: **bold**  `split`  ⟦2018 Q38⟧ past-paper chip  ⟨CHECK; note⟩ unverified tag
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "src/guide/odia-kriya-2.txt")
OUT = os.path.join(ROOT, "odia/guides/kriya-kala-guide.html")
QS = json.load(open(os.path.join(ROOT, "pyq-json/odia.json"), encoding="utf-8"))
QIDX = {(int(y), q["no"]): q for y, qs in QS.items() for q in qs}

OD = str.maketrans("0123456789", "୦୧୨୩୪୫୬୭୮୯")
od = lambda n: str(n).translate(OD)
LET = "କଖଗଘ"

# every Kriya and Kala question of the three papers must be cited somewhere (checked at the end)
_t = open(os.path.join(ROOT, "pyq/pyq-data.js"), encoding="utf-8").read()
_D = json.JSONDecoder().raw_decode(_t, _t.index(",D=") + 3)[0]
WANT = {(d["y"], d["q"]) for d in _D if d["t"] in ("od:kri", "od:kal")}
NV = {(d["y"], d["q"]) for d in _D if d["p"] == "od" and d.get("nv")}

esc = lambda s: html.escape(s, quote=False)
chapters, cur = [], None


def chip(y, q):
    cur["cites"].add((y, q))
    return '<span class="pyq">%s · %s</span>' % (od(y), od(q))


def inline(t):
    t = esc(t)
    t = re.sub(r"⟦(\d{4}) Q(\d+)⟧", lambda m: chip(int(m.group(1)), int(m.group(2))), t)
    def chk(m):
        note = re.sub(r"^CHECK;?\s*", "", m.group(1)).strip()
        return '<span class="chk">CHECK</span>' + ('<span class="chkn">%s</span>' % note if note else "")
    t = re.sub(r"⟨(CHECK[^⟩]*)⟩", chk, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r'<code>\1</code>', t)
    return re.sub(r"(</span>)([।,;:])", "\\1\u2060\\2", t)   # word joiner: a full stop never wraps away from its chip


def card(y, n):
    q = QIDX[(y, n)]
    cur["cites"].add((y, n))
    nv = (y, n) in NV
    head = '<div class="pqh"><span class="pqy">%s · ପ୍ରଶ୍ନ %s</span>%s</div>' % (
        od(y), od(n), '<span class="pqnv">ବାଦ୍</span>' if nv else "")
    opts = "".join('<li class="%s"><span class="pql">%s</span>%s</li>' % (
        "ok" if k == q["answer"] else "", LET[i], esc(v)) for i, (k, v) in enumerate(q["options"].items()))
    return '<figure class="pq">%s<p class="pqs">%s</p><ol class="pqo">%s</ol></figure>' % (
        head, esc(q["question"]).replace("\n", "<br>"), opts)


def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head, body = cells[0], cells[2:]
    h = "".join("<th>%s</th>" % inline(c) for c in head)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)
    return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, b)


LABEL = {"NOTE": "ଟିପ୍ପଣୀ", "WARN": "ସାବଧାନ", "TIP": "ପରାମର୍ଶ", "KEY": "ମନେ ରଖନ୍ତୁ"}
lines = open(SRC, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("#CH "):
        cid, title, eb = [x.strip() for x in ln[4:].split("|")]
        cur = {"id": cid, "title": title, "eb": eb, "out": [], "cites": set()}
        chapters.append(cur)
    elif ln.startswith("##"):
        cur["out"].append("<h3>%s</h3>" % inline(ln[2:].strip()))
    elif ln.strip() == "@OVERVIEW":
        cur["out"].append("@OVERVIEW")
    elif ln.startswith(">Q "):
        _, y, n = ln.split()
        cur["out"].append(card(int(y), int(n)))
    elif ln.strip() == ">CHECKS":
        items = []
        while i + 1 < len(lines) and lines[i + 1].startswith("??"):
            i += 1
            q, a = lines[i][2:].split("||")
            tag = ""
            if q.strip().startswith("ସମ୍ଭାବ୍ୟ:"):
                q, tag = q.strip()[len("ସମ୍ଭାବ୍ୟ:"):], '<span class="likely">ସମ୍ଭାବ୍ୟ</span>'
            items.append('<details><summary>%s%s</summary><p>%s</p></details>' % (tag, inline(q.strip()), inline(a.strip())))
        cur["out"].append('<div class="checks"><div class="checksh">ନିଜକୁ ପରଖ</div>%s</div>' % "".join(items))
    elif re.match(r">(NOTE|WARN|TIP|KEY):", ln):
        kind, title = ln[1:].split(":", 1)
        body = []
        while i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith((">", "#", "|", "- ")):
            i += 1
            body.append(lines[i])
        inner = "".join(("<p class='fx'>%s</p>" if b.startswith("`") and b.endswith("`") else "<p>%s</p>") % inline(b) for b in body)
        cur["out"].append('<aside class="co %s"><div class="coh"><span class="cok">%s</span>%s</div>%s</aside>' % (
            kind.lower(), LABEL[kind], inline(title.strip()), inner))
    elif ln.startswith("|"):
        rows = [ln]
        while i + 1 < len(lines) and lines[i + 1].startswith("|"):
            i += 1
            rows.append(lines[i])
        cur["out"].append(table(rows))
    elif ln.startswith("- "):
        items = [ln[2:]]
        while i + 1 < len(lines) and lines[i + 1].startswith("- "):
            i += 1
            items.append(lines[i][2:])
        cur["out"].append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in items))
    elif ln.startswith("`") and ln.endswith("`") and ln.count("`") == 2:
        cur["out"].append('<p class="fx">%s</p>' % inline(ln))
    elif ln.strip():
        cur["out"].append("<p>%s</p>" % inline(ln))
    i += 1

# ---------------------------------------------------------------- overview table (counts from the chips)
body = []
for c in chapters[1:-1]:
    cites = c["cites"]
    per = [sum(1 for y, _ in cites if y == yr) for yr in (2018, 2021, 2025)]
    body.append('<tr><td><a href="#%s">%s</a></td><td class="n">%s</td><td class="n">%s</td></tr>' % (
        c["id"], esc(c["title"]), od(len(cites)), " / ".join(od(p) for p in per)))
over = ('<div class="tw"><table class="ov"><thead><tr><th>ଅଧ୍ୟାୟ</th><th class="n">ପ୍ରଶ୍ନ</th><th class="n">୨୦୧୮ / ୨୦୨୧ / ୨୦୨୫</th></tr></thead>'
        '<tbody>%s</tbody></table></div><p class="small">କେତେକ ପ୍ରଶ୍ନ ଦୁଇ ଅଧ୍ୟାୟରେ ଆସିଛି, ତେଣୁ ଯୋଗଫଳ ୧୦୮ରୁ ଅଧିକ।</p>' % "".join(body))

allc = set().union(*(c["cites"] for c in chapters))
missing, extra = WANT - allc, allc - WANT
assert not missing, ("not cited", sorted(missing))
assert not extra, ("cited but not a Kriya/Kala question", sorted(extra))

# ---------------------------------------------------------------- page
nav, secs = [], []
n = len(chapters)
for k, c in enumerate(chapters):
    cnt = '<span class="nc">%s</span>' % od(len(c["cites"])) if c["cites"] and 0 < k < n - 1 else ""
    nav.append('<a href="#%s">%s%s</a>' % (c["id"], esc(c["title"]), cnt))
    pn = ""
    if k > 0:
        p = chapters[k - 1]
        pn += '<a class="pv" href="#%s"><span>ପୂର୍ବ</span>%s</a>' % (p["id"], esc(p["title"]))
    if k < n - 1:
        x = chapters[k + 1]
        pn += '<a class="nx" href="#%s"><span>ପରବର୍ତ୍ତୀ</span>%s</a>' % (x["id"], esc(x["title"]))
    inner = "".join(c["out"]).replace("@OVERVIEW", over)
    lead = ""
    if k == 0:
        words = sum(len(re.sub(r"<[^>]+>", " ", "".join(cc["out"])).split()) for cc in chapters)
        lead = ('<div class="crumb">ଓଡ଼ିଆ ପତ୍ର / ବ୍ୟାକରଣ / କ୍ରିୟା</div><h1>କ୍ରିୟା ଓ କାଳ</h1>'
                '<p class="meta">ପୂର୍ବ ପ୍ରଶ୍ନ ୧୦୮ · ଅଧ୍ୟାୟ %s · ପଢ଼ିବା ପ୍ରାୟ %s ମିନିଟ୍</p>' % (od(n - 1), od(round(words / 130 / 5) * 5)))
    secs.append('<section id="%s">%s<div class="eb">%s</div><h2>%s</h2>%s<nav class="pn">%s</nav></section>' % (
        c["id"], lead, esc(c["eb"]), esc(c["title"]), inner, pn))

CSS = r"""
:root{--bg:#fff;--side:#f8f7f4;--fg:#1d1c1a;--muted:#6f6b64;--line:#e7e4de;--soft:#f3f1ec;
  --accent:#b4501c;--accent-soft:#fbefe7;--ok:#17804a;--ok-soft:#e9f6ee;--warn:#a26106;--warn-soft:#fdf5e4;
  --red:#b42318;--tip:#1e6b5c;--tip-soft:#e8f4f1;
  --f:"Noto Sans Oriya","Noto Sans",system-ui,sans-serif;--f-mono:ui-monospace,"SF Mono",Menlo,monospace;
  /* names the draw-mode rail (ink_draw.css) expects */
  --blue:var(--accent);--blue-soft:var(--accent-soft);--paper:#fff;--grid:#f1eee8;--rule:var(--line);--f-pixel:var(--f-mono)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16.5px/1.8 var(--f);overflow-x:hidden}
a{color:var(--accent);text-decoration:none}
.top{position:sticky;top:0;z-index:30;height:52px;display:flex;align-items:center;gap:12px;padding:0 20px;
  background:rgba(255,255,255,.94);backdrop-filter:saturate(1.4) blur(8px);border-bottom:1px solid var(--line)}
.brand{font-weight:700;font-size:16px}
.brand i{font-style:normal;color:var(--accent)}
.top .sub{color:var(--muted);font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#navbtn{display:none;font:600 14px var(--f);border:1px solid var(--line);background:#fff;border-radius:8px;padding:3px 12px;color:var(--fg);cursor:pointer}
.wrap{display:flex;align-items:flex-start;max-width:1180px;margin:0 auto}
#nav{position:sticky;top:52px;flex:0 0 270px;height:calc(100vh - 52px);overflow-y:auto;padding:22px 14px 40px 20px;
  border-right:1px solid var(--line);background:var(--side)}
#nav .nh{font-size:12px;color:var(--muted);font-weight:600;padding:0 10px 8px}
#nav a{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 10px;border-radius:7px;
  color:var(--fg);font-size:14.5px;line-height:1.5}
#nav a:hover{background:var(--soft)}
#nav a.on{background:var(--accent-soft);color:var(--accent);font-weight:600}
.nc{flex:none;font-size:12px;color:var(--muted);background:#fff;border:1px solid var(--line);border-radius:20px;padding:0 8px;line-height:1.6}
#nav a.on .nc{border-color:transparent}
main{flex:1;min-width:0}
.col{max-width:780px;margin:0 auto;padding:28px 40px 80px}
section{padding-top:18px;scroll-margin-top:60px}
section + section{border-top:1px solid var(--line);margin-top:44px;padding-top:40px}
.crumb{font-size:13px;color:var(--muted)}
h1{font-size:38px;line-height:1.3;margin:6px 0 4px;letter-spacing:-.01em}
.meta{color:var(--muted);font-size:14px;margin:0 0 26px}
.eb{font-size:13px;color:var(--accent);font-weight:600}
h2{font-size:28px;line-height:1.35;margin:2px 0 14px}
h3{font-size:20px;line-height:1.4;margin:34px 0 8px}
p{margin:0 0 14px}
ul{margin:0 0 16px;padding-left:22px}
li{margin:4px 0}
strong{font-weight:700}
code{font-family:var(--f);font-size:.95em;background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:1px 6px;white-space:normal}
.fx{margin:8px 0 12px}
.fx code{display:inline-block;font-size:1.02em;padding:4px 12px;background:#fff;border-color:#d9d4ca;box-shadow:0 1px 0 var(--line)}
.small{font-size:13.5px;color:var(--muted)}
.pyq{display:inline-block;font-size:12px;line-height:1.5;font-weight:600;color:var(--accent);background:var(--accent-soft);
  border-radius:20px;padding:0 8px;margin:0 2px;white-space:nowrap;vertical-align:1px}
.chk{display:inline-block;font:700 10.5px/1.6 var(--f-mono);letter-spacing:.06em;color:#fff;background:var(--red);border-radius:4px;padding:0 5px;margin:0 4px;vertical-align:1px}
.chkn{color:var(--red);font-size:.92em}
.tw{margin:12px 0 18px;border:1px solid var(--line);border-radius:10px;overflow:hidden}
table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.6}
th{background:var(--soft);text-align:left;font-weight:600;color:#3d3a35}
th,td{padding:8px 12px;border-bottom:1px solid var(--line);vertical-align:top;overflow-wrap:break-word}
tr:last-child td{border-bottom:0}
td.n,th.n{text-align:right;white-space:nowrap}
.co{margin:16px 0 20px;border:1px solid var(--line);border-left:4px solid var(--muted);border-radius:8px;padding:12px 16px 2px;background:var(--soft)}
.co.warn{border-left-color:var(--warn);background:var(--warn-soft);border-color:#f2e2bd}
.co.tip{border-left-color:var(--tip);background:var(--tip-soft);border-color:#cfe6e0}
.co.key{border-left-color:var(--accent);background:var(--accent-soft);border-color:#f2d9c9}
.coh{font-weight:700;margin-bottom:4px}
.cok{display:inline-block;font-size:12px;font-weight:600;color:var(--muted);margin-right:8px}
.co.warn .cok{color:var(--warn)}.co.tip .cok{color:var(--tip)}.co.key .cok{color:var(--accent)}
.co p{margin:0 0 10px}
.pq{margin:16px 0 20px;border:1px solid var(--line);border-radius:10px;background:var(--side);padding:12px 16px 12px}
.pqh{display:flex;gap:8px;align-items:center;margin-bottom:4px}
.pqy{font-size:12.5px;font-weight:600;color:var(--muted)}
.pqnv{font-size:12px;font-weight:600;color:var(--red);border:1px solid var(--red);border-radius:20px;padding:0 7px}
.pqs{font-weight:600;margin:0 0 8px}
.pqo{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px}
.pqo li{margin:0;display:flex;gap:8px;align-items:baseline;background:#fff;border:1px solid var(--line);border-radius:7px;padding:4px 10px;font-size:15px;line-height:1.55}
.pql{flex:none;font-size:12.5px;color:var(--muted);font-weight:600}
.pqo li.ok{border-color:#9fd3b4;background:var(--ok-soft)}
.pqo li.ok::after{content:"✓";margin-left:auto;padding-left:6px;color:var(--ok);font-weight:700}
.checks{margin:26px 0 8px;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.checksh{background:var(--soft);font-weight:700;font-size:15px;padding:8px 16px;border-bottom:1px solid var(--line)}
details{border-bottom:1px solid var(--line)}
details:last-child{border-bottom:0}
summary{cursor:pointer;padding:9px 16px 9px 38px;position:relative;list-style:none;font-size:15.5px}
summary::-webkit-details-marker{display:none}
summary::before{content:"";position:absolute;left:16px;top:18px;width:7px;height:7px;border-right:2px solid var(--muted);border-bottom:2px solid var(--muted);transform:rotate(-45deg);transition:transform .15s}
details[open] summary::before{transform:rotate(45deg);top:15px}
details p{margin:0;padding:0 16px 12px 38px;color:#2f5b3f}
.likely{display:inline-block;font-size:11.5px;font-weight:600;color:var(--tip);background:var(--tip-soft);border-radius:20px;padding:0 8px;margin-right:8px;vertical-align:1px}
.pn{display:flex;gap:12px;margin-top:34px}
.pn a{flex:1;border:1px solid var(--line);border-radius:10px;padding:10px 14px;color:var(--fg);font-weight:600;font-size:15px;line-height:1.5}
.pn a:hover{border-color:var(--accent)}
.pn span{display:block;font-size:12px;color:var(--muted);font-weight:400}
.pn .nx{text-align:right}
.pn .pv:only-child{flex:0 1 50%}
.pn .nx:only-child{margin-left:auto;flex:0 1 50%}
footer{margin-top:50px;font-size:13px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px}
@media (max-width:900px){
  #navbtn{display:block}
  #nav{position:fixed;left:0;top:52px;z-index:29;width:min(300px,86vw);transform:translateX(-105%);transition:transform .2s;box-shadow:0 10px 30px rgba(0,0,0,.12)}
  #nav.open{transform:none}
  .col{padding:20px 18px 70px}
  h1{font-size:31px}h2{font-size:24px}h3{font-size:18.5px}
}
@media (max-width:520px){
  body{font-size:16px}
  .top{padding:0 12px;gap:10px}
  .top .sub{display:none}
  .pqo{grid-template-columns:1fr}
  th,td{padding:7px 8px}
  table{font-size:14px}
  .pn{flex-direction:column}
  .pn .pv:only-child,.pn .nx:only-child{flex:1}
}
"""

JS = r"""
(function(){
var nav=document.getElementById('nav'),btn=document.getElementById('navbtn'),links=[].slice.call(nav.querySelectorAll('a')),
    secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
btn.addEventListener('click',function(e){e.stopPropagation();var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
document.addEventListener('click',function(e){if(nav.classList.contains('open')&&!nav.contains(e.target)){nav.classList.remove('open');btn.setAttribute('aria-expanded',false)}});
links.forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded',false)})});
var last=-1;
function spy(){var y=window.scrollY+90,idx=0;for(var i=0;i<secs.length;i++){if(secs[i].offsetTop<=y)idx=i}
  if(idx!==last){last=idx;links.forEach(function(a,j){a.classList.toggle('on',j===idx)});
    var on=links[idx];if(on&&nav.scrollHeight>nav.clientHeight){var r=on.getBoundingClientRect(),nr=nav.getBoundingClientRect();
      if(r.top<nr.top+40||r.bottom>nr.bottom-40)nav.scrollTop+=r.top-nr.top-nr.height/3}}}
window.addEventListener('scroll',spy,{passive:true});spy();
})();
"""

page = """<!doctype html>
<html lang="or"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>କ୍ରିୟା ଓ କାଳ · ଓଡ଼ିଆ ବ୍ୟାକରଣ</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Oriya:wght@400;600;700&family=Noto+Sans:wght@400;600;700&display=swap">
<style>%s</style></head>
<body>
<header class="top"><button id="navbtn" aria-expanded="false" aria-controls="nav">ସୂଚୀ</button><div class="brand">କ୍ରିୟା <i>ଓ</i> କାଳ</div><span class="sub">ଓଡ଼ିଆ ବ୍ୟାକରଣ · ପୂର୍ବ ପ୍ରଶ୍ନ ୨୦୧୮–୨୦୨୫</span></header>
<div class="wrap">
<nav id="nav"><div class="nh">ସୂଚୀପତ୍ର</div>%s</nav>
<main><div class="col">
%s
<footer>ଉତ୍ତର: ଉଦ୍ୟମ IAS ପୁସ୍ତକ, ଯାହା OPSC ଉତ୍ତରମାଳା ଅନୁସରଣ କରେ। ପ୍ରଶ୍ନ: ଓଡ଼ିଆ ପତ୍ର ୨୦୧୮, ୨୦୨୧, ୨୦୨୫।</footer>
</div></main>
</div>
<script>%s</script>
<script src="../../assets/pen-scroll.js?v=8" defer></script>
</body></html>
""" % (CSS, "".join(nav), "\n".join(secs), JS)

INK_CSS = open(os.path.join(ROOT, "src/tools/ink_draw.css"), encoding="utf-8").read()
INK_JS = open(os.path.join(ROOT, "src/tools/ink_draw.js"), encoding="utf-8").read()
page = page.replace("</style></head>", INK_CSS + "</style></head>", 1)
page = page.replace("</body></html>", "<script>window.ASO_INK_KEY='aso-ink-odia-kriya-kala-2027';</script>\n<script>\n" + INK_JS + "</script>\n</body></html>", 1)

open(OUT, "w", encoding="utf-8").write(page)
words = sum(len(re.sub(r"<[^>]+>", " ", "".join(c["out"])).split()) for c in chapters)
print("wrote", os.path.relpath(OUT, ROOT), len(page) // 1024, "KB,", words, "words,", len(allc), "questions cited,",
      {c["id"]: len(c["cites"]) for c in chapters})
