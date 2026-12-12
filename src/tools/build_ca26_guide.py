#!/usr/bin/env python3
"""Build ga/guides/ca-jan-nov-2026.html from ONE source: ga/guides/ca-jan-nov-2026.md

    python3 src/tools/build_ca26_guide.py      (then python3 src/tools/add_pen_scroll.py)

The .md is the whole guide (its section "00 · About this file" explains the layout for people and LLMs):
  # Title, then the intro paragraph (the page's first paragraph)
  ## 00 · About this file          skipped on the page
  ## 01 · What the past papers ask  plain Markdown: paragraphs, ### sub-headings, | tables |, - lists, **bold**, *italic*
  ## NN · Chapter                   first line "Past-paper weight: NN% (...)"; ### sub-heading; #### item:
      - When: Feb 2026 · Tier: A
      - Check: what is unsure       (only when unconfirmed)
      - What: … / - Facts: a · b / - Family: …
      - Likely question: stem — Answer: x
      - Sources: url | url
The builder adds a table of items per chapter to chapter 01, a tier-A one-line chapter and the CHECK list.
"""
import html, os, re, collections
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MD = os.path.join(ROOT, "ga/guides/ca-jan-nov-2026.md")
OUT = os.path.join(ROOT, "ga/guides/ca-jan-nov-2026.html")
# fixed anchors for chapters the hub links to; any new chapter gets an id made from its title
IDS = {"What the past papers ask": "pyq", "Defence and internal security": "defence",
       "International affairs and organisations": "world", "Reports, indices and the economy": "reports",
       "Environment, science and space": "envsci", "Schemes, laws, courts and days": "govt",
       "Odisha": "odisha", "Awards, sports, books and people": "people"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# ------------------------------------------------------------------ css (reference manual, light only)
ref = open(os.path.join(ROOT, "ga/guides/reference-manual.html"), encoding="utf-8").read()
css = ref[ref.index("<style>") + 7: ref.index("</style>")]
css = re.sub(r"@media \(prefers-color-scheme: dark\)\{.*?\n\}\n", "", css, flags=re.S)
css = re.sub(r':root\[data-theme="dark"\]\{.*?\}\n', "", css, flags=re.S)
css += """
.chk{display:inline-block;font-family:var(--f-mono);font-size:9.5px;letter-spacing:.08em;color:var(--warn);border:1px dotted var(--warn);padding:0 5px;line-height:1.7;vertical-align:2px;white-space:nowrap;background:var(--warn-soft)}
.chkn{font-style:italic;font-size:.9em;color:var(--warn)}
.stats{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:14px}
.navg{font-family:var(--f-mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding:12px 20px 2px}
.it{border-top:1px dotted var(--rule);padding:16px 0 10px}
.it h4{font-family:var(--f-serif);font-weight:500;font-size:1.16rem;line-height:1.3;margin:6px 0 2px;overflow-wrap:anywhere}
.it p{margin:6px 0;overflow-wrap:anywhere}
.it .k{font-family:var(--f-mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-right:6px}
.it .fx{font-size:1rem;line-height:1.6}
.it .fam{font-size:.96rem;color:#333}
.it .src{font-family:var(--f-mono);font-size:10.5px;letter-spacing:.04em;color:var(--muted);margin-top:4px}
.it .src a{color:var(--muted)}
.it details.qa{border-bottom:none;margin-top:4px}
.it details.qa summary{padding-left:0;font-size:1rem}
.it details.qa summary::before{position:static;display:block;margin:0 0 2px;content:"Likely question";font-family:var(--f-mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.it details.qa p{margin:4px 0 8px;padding:6px 10px;background:var(--blue-soft);color:var(--fg)}
.tg{display:inline-block;font-family:var(--f-mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;padding:0 6px;line-height:1.8;margin-right:6px;border:1px solid var(--blue);color:var(--blue);white-space:nowrap}
.tg.A{background:var(--blue);color:var(--on-blue)}
.tg.C{border-color:var(--rule);color:var(--muted)}
.tg.mo{border-color:var(--rule);color:var(--fg)}
.tg.mo{white-space:normal;max-width:100%}
.filt{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:10px 0;border-bottom:1px dotted var(--rule);margin-top:26px}
.filt .lab{font-family:var(--f-mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-right:4px}
.filt .btn[aria-pressed="true"]{border-color:var(--blue);color:var(--blue)}
body.fA .it.B,body.fA .it.C,body.fAB .it.C{display:none}
.quick li{margin:5px 0;line-height:1.5}
.quick .m{font-family:var(--f-mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-right:6px}
.bar-v{display:inline-block;height:9px;background:var(--blue);vertical-align:0}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
"""

# ------------------------------------------------------------------ helpers
def esc(t):
    return html.escape(t or "", quote=False)

def inline(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t

def month_of(when):
    """(year, month index 1-12) of the first month named in a 'when' line; (2026, 0) if none."""
    m = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*(?:[–-]\s*\w+\.?\s*)?(\d{4})?", when or "")
    if not m:
        return (2026, 0)
    y = re.search(r"(20\d\d)", when)
    return (int(y.group(1)) if y else 2026, MONTHS.index(m.group(1)) + 1)

def slug(t):
    return IDS.get(t) or re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def parse_md(path):
    """-> (intro, chapters) ; chapter = dict(title, weight, lines (chapter 01) or subs [(sub, [items])])"""
    intro, chapters, cur, sub, it = "", [], None, None, None
    lines = open(path, encoding="utf-8").read().split("\n")
    pre = []
    for ln in lines:
        s = ln.rstrip()
        m = re.match(r"^## (\d+)\s*·\s*(.+)$", s)
        if m:
            cur = dict(no=int(m.group(1)), title=m.group(2).strip(), weight=None, lines=[], subs=[])
            chapters.append(cur); sub = it = None; continue
        if cur is None:
            if s and not s.startswith("# "): pre.append(s)
            continue
        if cur["no"] <= 1:
            cur["lines"].append(s); continue
        m = re.match(r"^Past-paper weight:\s*([\d.]+)%", s)
        if m and it is None:
            cur["weight"] = float(m.group(1)); continue
        if s.startswith("### "):
            sub = (s[4:].strip(), []); cur["subs"].append(sub); it = None; continue
        if s.startswith("#### "):
            if sub is None:
                sub = ("News", []); cur["subs"].append(sub)
            it = {"title": s[5:].strip(), "tier": "B", "chk": "", "when": ""}; sub[1].append(it); continue
        m = re.match(r"^- (When|Check|What|Facts|Family|Likely question|Sources):\s*(.*)$", s)
        if m and it is not None:
            k, v = m.group(1), m.group(2).strip()
            if k == "When":
                mm = re.match(r"^(.*?)\s*·\s*Tier:\s*([ABC])\s*$", v)
                it["when"], it["tier"] = (mm.group(1), mm.group(2)) if mm else (v, "B")
            elif k == "Check": it["chk"] = v or "not confirmed"
            elif k == "Likely question":
                q, _, a = v.rpartition(" — Answer: ")
                it["likely"] = ("%s [Ans: %s]" % (q, a)) if q else v
            elif k == "Sources": it["src"] = v
            else: it[k.lower()] = v
    intro = " ".join(pre)
    for c in chapters:
        for _, its in c["subs"]:
            for x in its: x["ym"] = month_of(x["when"])
    return intro, chapters

def md_inline(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", t)

def md_block(lines, chno):
    """Small Markdown renderer for chapter 01: paragraphs, ### (numbered), tables, lists."""
    out, i, h3 = [], 0, 0
    while i < len(lines):
        s = lines[i]
        if not s.strip(): i += 1; continue
        if s.startswith("### "):
            h3 += 1
            out.append('<h3><span class="h3n">%d.%d</span>%s</h3>' % (chno, h3, md_inline(s[4:].strip()))); i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.match(r"^:?-+:?$", c) for c in r)]
            num = [all(re.match(r"^[\d*%., ]*$", r[k]) for r in body if k < len(r)) for k in range(len(head))]
            t = '<div class="tw"><table class="t"><thead><tr>%s</tr></thead><tbody>' % "".join(
                '<th%s>%s</th>' % (' class="num"' if num[k] and k else "", md_inline(h)) for k, h in enumerate(head))
            for r in body:
                r = (r + [""] * len(head))[:len(head)]
                t += "<tr>%s</tr>" % "".join('<td data-l="%s"%s>%s</td>' % (esc(head[k]), ' class="num"' if num[k] and k else "", md_inline(c)) for k, c in enumerate(r))
            out.append(t + "</tbody></table></div>"); continue
        if s.startswith("- "):
            ul = []
            while i < len(lines) and lines[i].startswith("- "):
                ul.append(lines[i][2:]); i += 1
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % md_inline(x) for x in ul)); continue
        para = [s]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(###|\||- )", lines[i]):
            para.append(lines[i]); i += 1
        out.append("<p>%s</p>" % md_inline(" ".join(para)))
    return "".join(out), h3

def item_html(it, num):
    tier = it["tier"]
    tiername = {"A": "A · very likely", "B": "B · possible", "C": "C · background"}[tier]
    head = '<span class="tg %s">%s</span><span class="tg mo">%s</span>' % (tier, tiername, esc(it.get("when", "2026")))
    if it["chk"]:
        head += '<span class="chk">CHECK</span>'
    s = '<article class="it %s" id="i%s"><div>%s</div><h4>%s</h4>' % (tier, num, head, inline(it["title"]))
    if it.get("what"):
        s += "<p>%s</p>" % inline(it["what"])
    if it.get("facts"):
        s += '<p class="fx"><span class="k">Facts</span>%s</p>' % inline(it["facts"])
    if it.get("family"):
        s += '<p class="fam"><span class="k">Family</span>%s</p>' % inline(it["family"])
    if it["chk"]:
        s += '<p class="chkn">Check: %s</p>' % inline(it["chk"])
    lk = it.get("likely", "")
    if lk:
        m = re.search(r"\[\s*Ans(?:wer)?\s*[:.-]?\s*(.+?)\]\s*$", lk)
        q, a = (lk[:m.start()].strip(), m.group(1).strip()) if m else (lk, "see the facts above")
        s += '<details class="qa"><summary>%s</summary><p>Answer: %s</p></details>' % (inline(q), inline(a))
    urls = [u.strip() for u in re.split(r"\s*\|\s*|\s+(?=https?://)", it.get("src", "")) if u.strip().startswith("http")]
    if urls:
        links = []
        for u in urls[:4]:
            d = urlparse(u).netloc.replace("www.", "")
            links.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(u), esc(d)))
        s += '<p class="src">Sources · %s</p>' % " · ".join(links)
    return s + "</article>"

# ------------------------------------------------------------------ build
intro, md_ch = parse_md(MD)
chapters = []   # (id, title, eyebrow, html, items)
all_items, plan_rows, n = [], "", 0
an_h3 = 0
for c in md_ch:
    if c["no"] == 0:
        continue
    if c["no"] == 1:
        body, an_h3 = md_block(c["lines"], 1)
        chapters.append((slug(c["title"]), c["title"], "Analysis · 2018, 2021, 2025", body, []))
        continue
    items = [it for _, its in c["subs"] for it in its]
    tiers = collections.Counter(it["tier"] for it in items)
    share = c["weight"] or 0
    body = ('<div class="eyebrow" style="margin-top:14px">Past-paper weight <b>%.0f%%</b> · %d items · A %d · B %d · C %d</div>' % (
        share, len(items), tiers["A"], tiers["B"], tiers["C"]))
    k = len(chapters) + 1
    for j, (sub, its) in enumerate(c["subs"], 1):
        body += '<h3><span class="h3n">%d.%d</span>%s</h3>' % (k, j, esc(sub))
        for it in its:
            n += 1
            it["num"] = n; it["ch"] = c["title"]
            body += item_html(it, n)
            all_items.append(it)
    plan_rows += '<tr><td>%s</td><td class="num" data-l="Weight">%.0f%%</td><td class="num" data-l="Items">%d</td><td class="num" data-l="Tier A">%d</td></tr>' % (
        esc(c["title"]), share, len(items), tiers["A"])
    chapters.append((slug(c["title"]), c["title"], "News · Jan–Nov 2026", body, items))

tot_items = len(all_items)
tot_A = sum(1 for it in all_items if it["tier"] == "A")
plan = ('<h3><span class="h3n">1.%d</span>How this guide shares its space</h3>'
        '<div class="tw"><table class="t"><thead><tr><th>Chapter</th><th class="num">Weight</th><th class="num">Items</th><th class="num">Tier A</th></tr></thead><tbody>%s'
        '<tr><td><strong>Total</strong></td><td class="num" data-l="Weight"><strong>100%%</strong></td><td class="num" data-l="Items"><strong>%d</strong></td><td class="num" data-l="Tier A"><strong>%d</strong></td></tr></tbody></table></div>'
        '<p>Each item has a tier. <strong>A</strong> (very likely) is a type the paper asks again and again, a headline, '
        'a first or a record, or a new edition of something already asked. <strong>B</strong> is possible. '
        '<strong>C</strong> is background. Use the buttons at the top to see only A, or A and B, for fast revision. '
        'Items that rest on one report, or on sources that disagree, carry a <span class="chk">CHECK</span> tag.</p>') % (an_h3 + 1, plan_rows, tot_items, tot_A)
cid, t0, e0, h0, _ = chapters[0]
chapters[0] = (cid, t0, e0, h0 + plan, [])

# quick sheet of tier A
q = '<p>Every tier-A item in one line, in chapter order. Read it in the last week.</p>'
for cid, title, eb, body, items in list(chapters[1:]):
    its = [it for it in items if it["tier"] == "A"]
    if not its:
        continue
    q += "<h3>%s</h3><ul class=\"quick\">" % esc(title)
    for it in its:
        fx = " · ".join([x.strip() for x in it.get("facts", "").split("·")][:3])
        q += '<li><span class="m">%s</span><a href="#i%d">%s</a>%s%s</li>' % (
            esc(it.get("when", "")), it["num"], inline(it["title"]), (" — " + inline(fx)) if fx else "",
            ' <span class="chk">CHECK</span>' if it["chk"] else "")
    q += "</ul>"
chapters.append(("quick", "Tier A in one line each", "Revision · last week", q, []))

chk = [it for it in all_items if it["chk"]]
c = "<p>These %d items rest on one report, or the sources disagree. Confirm them before you learn them by heart.</p><ul>" % len(chk)
c += "".join('<li><a href="#i%d">%s</a> <i class="chkn">%s</i></li>' % (it["num"], inline(it["title"]), inline(it["chk"])) for it in chk)
c += "</ul>"
chapters.append(("check", "CHECK list", "Revision · to confirm", c, []))

# ------------------------------------------------------------------ page
def words(h):
    return len(re.sub(r"<[^>]+>", " ", h).split())

secs, nav, toc = [], [], []
for k, (cid, title, eb, body, items) in enumerate(chapters):
    num = "%02d" % (k + 1)
    secs.append('<section id="%s"><div class="sectrule"><span class="eyebrow">Chapter <b>%s</b> · %s</span><span class="line"></span></div><h2>%s</h2>%s</section>' % (
        cid, num, esc(eb), esc(title), body))
    nav.append('<a href="#%s"><span class="n">%s</span>%s</a>' % (cid, num, esc(title)))
    cnt = ("%d items" % len(items)) if items else ("%d min" % max(2, round(words(body) / 210)))
    toc.append('<li><span class="n">%s.</span><a href="#%s">%s</a><span class="dots"></span><span class="c">%s</span></li>' % (num, cid, esc(title), cnt))

total_words = sum(words(c[3]) for c in chapters)
head = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASO Current Affairs Jan–Nov 2026</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>%s</style></head><body>
<div class="bar"><div class="bar-in"><button class="btn" id="navbtn" aria-expanded="false" aria-controls="nav">Contents</button><b>ASO 2027 · CURRENT AFFAIRS 2026</b></div>
<nav id="nav">%s</nav>
<div class="chap" id="chap"><div class="chap-k">Now reading</div><div class="chap-n" id="chapN">Start here</div><div class="chap-bar"><i id="chapBar"></i></div><div class="chap-m"><span><b id="chapPct">0%%</b></span><span id="chapMin"></span></div></div></div>
<main><div class="col">
<header class="mast"><h1>Current Affairs, Jan–Nov 2026</h1><p class="tag">Every 2026 news item with a real chance<br>in <b>GA Paper I</b>, ranked by what<br>the 2018, 2021 and 2025 papers asked.</p></header>
<div class="orn" aria-hidden="true">· · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·</div>
<p class="dropcap">%s</p>
<div class="stats"><span class="count">%d items</span><span class="count">%d tier A</span><span class="count">%d chapters</span><span class="count">about %s words</span></div>
<div class="toc"><div class="tochead"><h2>Table of Contents.</h2><span class="line"></span><span class="r"><span>%d</span> chapters</span></div><ol class="toclist">%s</ol></div>
<div class="filt" role="group" aria-label="Show tiers"><span class="lab">Show</span><button class="btn" data-f="" aria-pressed="true">All</button><button class="btn" data-f="fAB" aria-pressed="false">A + B</button><button class="btn" data-f="fA" aria-pressed="false">A only</button></div>
""" % (css, "".join(nav), md_inline(intro), tot_items, tot_A, len(chapters), "{:,}".format(round(total_words, -2)), len(chapters), "".join(toc))
foot = """</div></main>
<button class="btn" id="up" aria-label="Back to top">Top</button>
<footer><div class="col"><p>OPSC ASO 2027 · Current Affairs Jan–Nov 2026 · built 12 Dec 2026 from the 2018, 2021 and 2025 GA papers and news from January to November 2026.</p><p>Tags marked CHECK rest on one report or on sources that disagree: confirm them before the exam.</p></div></footer>
<script>
(function(){
var nav=document.getElementById('nav'),btn=document.getElementById('navbtn'),links=[].slice.call(nav.querySelectorAll('a')),secs=links.map(function(a){return document.querySelector(a.getAttribute('href'))});
btn.onclick=function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)};
links.forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded',false)})});
document.getElementById('up').onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};
var fb=[].slice.call(document.querySelectorAll('.filt .btn')),FK='aso-ca26-filter';
function setF(f){document.body.classList.remove('fA','fAB');if(f)document.body.classList.add(f);fb.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')===f)});try{localStorage.setItem(FK,f)}catch(e){}}
fb.forEach(function(b){b.onclick=function(){setF(b.getAttribute('data-f'))}});
try{setF(localStorage.getItem(FK)||'')}catch(e){}
var cn=document.getElementById('chapN'),cb=document.getElementById('chapBar'),cp=document.getElementById('chapPct');
function spy(){
  var y=window.scrollY+120,idx=0;
  for(var i=0;i<secs.length;i++){ if(secs[i].offsetTop<=y) idx=i; }
  var s=secs[idx],top=s.offsetTop,h=s.offsetHeight,p=Math.max(0,Math.min(1,(window.scrollY+100-top)/Math.max(1,h-window.innerHeight*0.5)));
  links.forEach(function(a,j){a.classList.toggle('on',j===idx)});
  cn.textContent=links[idx].textContent.replace(/^\\d+/,'');
  cb.style.width=Math.round(p*100)+'%';cp.textContent=Math.round(p*100)+'%';
}
var tk=false;window.addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(function(){spy();tk=false})}},{passive:true});spy();
})();
</script></body></html>"""
page = head + "\n".join(secs) + foot
INK_CSS = open(os.path.join(ROOT, "src/tools/ink_draw.css"), encoding="utf-8").read()
INK_JS = open(os.path.join(ROOT, "src/tools/ink_draw.js"), encoding="utf-8").read()
page = page.replace("</style></head>", INK_CSS + "</style></head>", 1)
page = page.replace("</body></html>", "<script>window.ASO_INK_KEY='aso-ink-ca26';</script>\n<script>\n" + INK_JS + "</script></body></html>", 1)
open(OUT, "w", encoding="utf-8").write(page)
print("wrote", OUT, len(page), "bytes;", tot_items, "items;", tot_A, "tier A;", len(chk), "CHECK;", total_words, "words")
