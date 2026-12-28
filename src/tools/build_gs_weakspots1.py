#!/usr/bin/env python3
"""Build ga/guides/gs-weak-spots-1.html: the reinforcement guide on the 55 questions lost in GS Mock 12 (28 Dec 2026).

    python3 src/tools/build_gs_weakspots1.py     (then python3 src/tools/add_pen_scroll.py)

Text: src/guide/gs-weak-1.txt, same markup as weak-2-short.txt (#CH, |tables|, >KEY: boxes, ?? q||a, **bold**, *italic*, ⟦2025 Q9⟧), plus
  @@q 58 || why || cue || answer     the full question box: stem and options come from the mock page itself, the pick from PICK below;
                                     cue and answer also make one row of the last page
  @@sheet                            the one-page list of all the questions
Hide answers (button in the bar) covers the answers without moving anything; a tap on a question or a row shows it.
"""
import html, importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "ga/guides/gs-weak-spots-1.html")
rd = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()

# The user's picks in GS Mock 12 (Copy answers report, 28 Dec 2026); None = skipped
PICK = {1: 3, 3: None, 4: 2, 12: None, 14: None, 19: None, 20: 3, 22: None, 25: None, 26: None, 28: None, 30: None, 31: None,
    33: None, 36: 2, 37: 3, 38: 3, 39: None, 41: None, 43: None, 44: 1, 46: 0, 49: None, 52: None, 53: 0, 54: 3, 56: 1,
    57: 2, 58: 3, 59: None, 60: 3, 62: 1, 65: 1, 67: None, 68: 2, 69: None, 70: None, 72: 2, 73: 2, 75: 0, 76: None, 77:
    None, 78: 0, 80: None, 81: None, 82: None, 84: 3, 86: 2, 87: None, 88: 0, 89: 3, 91: 2, 94: None, 96: 0, 97: 3}

page12 = rd("ga/mocks/gs-mock-12.html")
Q = json.JSONDecoder().raw_decode(page12[page12.index("var Q = ") + 8:])[0]
sp = importlib.util.spec_from_file_location("m12", os.path.join(ROOT, "src/tools/gs_mock12_questions.py"))
m12 = importlib.util.module_from_spec(sp); sp.loader.exec_module(m12)
key = lambda x: re.sub(r"\W+", "", x)[:80]
LEVEL = {key(q["q"]): {"E": "easy", "M": "medium", "H": "hard"}[l[0]] for q, l in zip(m12.Q, m12.LEVEL)}

css = rd("ga/guides/reference-manual.html")
css = css[css.index("<style>") + 7: css.index("</style>")]
css = re.sub(r"@media \(prefers-color-scheme: dark\)\{.*?\n\}\n", "", css, flags=re.S)
css = re.sub(r':root\[data-theme="dark"\]\{.*?\}\n', "", css, flags=re.S)
css += """
.stats{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:14px}
.navg{font-family:var(--f-mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding:12px 20px 2px}
.box.next .qas{margin-top:8px}.box.next details.qa p{background:var(--blue)}
.t td:empty{height:0}
.qh{font-family:var(--f-mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:34px 0 0;padding-top:14px;border-top:1px solid var(--fg)}
.q{position:relative;margin:12px 0;padding:12px 16px 12px;background:var(--paper);border:1px solid var(--rule);scroll-margin-top:80px}
.q .h{display:flex;flex-wrap:wrap;gap:2px 12px;font-family:var(--f-mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.q .h b{color:var(--blue);font-weight:500}.q .h .pk{color:var(--warn)}
.q .s{margin:0 0 6px;line-height:1.5}
.q ol{list-style:none;margin:0;padding:0}
.q li{display:grid;grid-template-columns:2.1em minmax(0,1fr);line-height:1.45;padding:2px 0}
.q li::before{content:none}
.q li>span:first-child{font-family:var(--f-mono);font-size:12px;color:var(--muted);line-height:1.9}
.q .m{font-family:var(--f-mono);font-size:11px;letter-spacing:.04em;white-space:nowrap;margin-left:8px}
.q .ok{color:var(--blue)}.q .no{color:var(--warn)}
.q .why{margin:8px 0 0;padding-left:12px;border-left:2px solid var(--blue);line-height:1.5}
.sheet .n a{font-family:var(--f-mono);font-size:12px;color:var(--blue);text-decoration:none;white-space:nowrap}
@media (max-width:640px){.sheet td:nth-child(2)::before,.sheet td.a::before{content:none!important}.sheet td.a{padding-left:8px}}
/* test yourself: answers are covered, their space stays, so nothing moves */
.quiz .q,.quiz .sheet tbody tr{cursor:pointer}
.quiz .q:not(.open) :is(.pk,.m,.why){visibility:hidden}
.quiz .q:not(.open) .ok{color:inherit}.quiz .q:not(.open) .no{color:inherit}
.quiz .q:not(.open)::after{content:"Tap to see the answer";position:absolute;left:16px;bottom:14px;font-family:var(--f-mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--blue)}
.quiz .sheet tbody tr:not(.open) td.a>span{visibility:hidden}
.quiz .sheet tbody tr:not(.open) td.a{background:var(--blue-soft)}
#quiz{white-space:nowrap}#quiz[aria-pressed=true]{background:var(--blue);border-color:var(--blue);color:#fff}
"""

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?![*\s])(.+?)(?<![*\s])\*(?![*\w])", r"<em>\1</em>", t)
    t = re.sub(r"⟦([^⟧]+)⟧", lambda m: '<span class="pyq">%s</span>' % m.group(1), t)
    return re.sub(r"\s+([.,;:])", r"\1", t).replace("  ", " ")

sheet, chapters, cur = [], [], None
def words(t): cur["words"] += len(re.sub(r"<[^>]+>", " ", t).split())
def put(t): cur["parts"].append(t); words(t)

def question(n, why, cue, ans):
    q, pick = Q[n - 1], PICK[n]
    sheet.append((n, cue, ans))
    lis = ""
    for i, o in enumerate(q["o"]):
        c, mk = "", ""
        if i == q["a"]: c, mk = "ok", '<span class="m">✓ right</span>'
        elif i == pick: c, mk = "no", '<span class="m">✗ your pick</span>'
        lis += '<li><span>(%s)</span><span class="%s">%s%s</span></li>' % ("ABCD"[i], c, html.escape(o, quote=False), mk)
    pk = "you skipped it" if pick is None else "you chose (%s)" % "ABCD"[pick]
    return ('<div class="q" id="q%d"><p class="h"><b>Q%d</b><span>%s</span><span class="pk">%s</span></p><p class="s">%s</p><ol>%s</ol>'
            '<p class="why"><strong>Why:</strong> %s</p></div>') % (n, n, LEVEL[key(q["q"])], pk, html.escape(q["q"], quote=False).replace("\n", "<br>"), lis, inline(why))

lines = rd("src/guide/gs-weak-1.txt").split("\n"); i = 0
while i < len(lines):
    ln = lines[i].rstrip()
    if not ln.strip(): i += 1; continue
    if ln.startswith("#CH "):
        cid, title, eb = [p.strip() for p in ln[4:].split("|")]; title = re.sub(r"^\d+\. ", "", title)
        cur = dict(id=cid, title=title, eb=eb, parts=[], words=0); chapters.append(cur); i += 1; continue
    if ln.startswith("@@q "):
        put('<h3 class="qh">Your questions</h3>')
        while i < len(lines) and lines[i].startswith("@@q "):
            n, why, cue, ans = [x.strip() for x in lines[i][4:].split("||")]
            put(question(int(n), why, cue, ans)); i += 1
        continue
    if ln.strip() == "@@sheet": cur["parts"].append("@@SHEET@@"); i += 1; continue
    if ln.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip()[1:-1].split("|")]); i += 1
        head, body = rows[0], rows[2:]
        for r in body:
            if len(r) != len(head): sys.exit("table row has %d cells, not %d: %s" % (len(r), len(head), r))
        put('<div class="tw"><table class="t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
            "".join("<th>%s</th>" % inline(h) for h in head),
            "".join("<tr>%s</tr>" % "".join('<td data-l="%s">%s</td>' % (html.escape(head[k]), inline(c)) if c else "<td></td>" for k, c in enumerate(r)) for r in body)))
        continue
    if ln.startswith(">"):
        kind, title = re.match(r">(KEY|TIP|NEXT):(.*)", ln).groups(); i += 1; body = []
        while i < len(lines) and lines[i].strip(): body.append(lines[i].rstrip()); i += 1
        out = '<aside class="box %s"><p class="box-t">%s</p>' % (kind.lower(), inline(title.strip()))
        qa = [b for b in body if b.startswith("?? ")]; li = [b for b in body if b.startswith("- ")]
        if qa: out += '<div class="qas">%s</div>' % "".join('<details class="qa"><summary>%s</summary><p>%s</p></details>' % tuple(inline(x.strip()) for x in b[3:].split("||", 1)) for b in qa)
        if li: out += "<ul>%s</ul>" % "".join("<li>%s</li>" % inline(b[2:]) for b in li)
        out += "".join("<p>%s</p>" % inline(b) for b in body if b not in qa and b not in li)
        put(out + "</aside>"); continue
    para = [ln]; i += 1
    while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|@@)", lines[i]): para.append(lines[i].rstrip()); i += 1
    put("<p>%s</p>" % inline(" ".join(para)))

got = sorted(n for n, _, _ in sheet)
if got != sorted(PICK): sys.exit("questions missing or doubled: %s" % sorted(set(got) ^ set(PICK)))
tbl = '<div class="tw"><table class="t sheet"><thead><tr><th>Q</th><th>Say the answer</th><th>Answer</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(
    '<tr><td class="n" data-l="Q"><a href="#q%d">Q%d</a></td><td data-l="Say the answer">%s</td><td class="a" data-l="Answer"><span><strong>%s</strong></span></td></tr>' % (n, n, inline(c), inline(a)) for n, c, a in sheet)
for c in chapters: c["parts"] = [tbl if x == "@@SHEET@@" else x for x in c["parts"]]

secs, nav, toc, last = [], [], [], None
for k, c in enumerate(chapters):
    num, grp = "%02d" % k, c["eb"].split("·")[0].strip()
    secs.append('<section id="%s"><div class="sectrule"><span class="eyebrow">Chapter <b>%s</b> · %s</span><span class="line"></span></div><h2>%s</h2>%s</section>' % (
        c["id"], num, html.escape(c["eb"]), html.escape(c["title"]), "".join(c["parts"])))
    if k and grp != last: nav.append('<div class="navg">%s</div>' % html.escape(grp.capitalize())); last = grp
    nav.append('<a href="#%s"><span class="n">%s</span>%s</a>' % (c["id"], num, html.escape(c["title"])))
    nq = "".join(c["parts"]).count('class="q" id=')
    toc.append('<li><span class="n">%s.</span><a href="#%s">%s</a><span class="dots"></span><span class="c">%s</span></li>' % (num, c["id"], html.escape(c["title"]), "%d Q" % nq if nq else "2 min" if not k else "55 Q"))
total = sum(c["words"] for c in chapters)

head = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASO GS Weak Spots 1 · Mock 12</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>%s</style></head><body>
<div class="bar"><div class="bar-in"><button class="btn" id="navbtn" aria-expanded="false" aria-controls="nav">Contents</button><b>GS WEAK SPOTS 1</b><button class="btn" id="quiz" aria-pressed="false">Hide answers</button></div>
<nav id="nav">%s</nav>
<div class="chap" id="chap"><div class="chap-k">Now reading</div><div class="chap-n" id="chapN">Start here</div><div class="chap-bar"><i id="chapBar"></i></div><div class="chap-m"><span><b id="chapPct">0%%</b></span><span id="chapMin"></span></div></div></div>
<main><div class="col">
<header class="mast"><h1>GS Weak Spots 1</h1><p class="tag">The <b>55 questions</b> you got wrong<br>or skipped in GS Mock 12,<br>with the facts around each one.</p></header>
<div class="orn" aria-hidden="true">· · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·</div>
<div class="stats"><span class="count">13 families</span><span class="count">28 wrong · 27 skipped</span><span class="count">about %s words</span><span class="count">Paper I · General Awareness</span></div>
<div class="toc"><div class="tochead"><h2>Table of Contents.</h2><span class="line"></span><span class="r"><span>55</span> questions</span></div><ol class="toclist">%s</ol></div>
""" % (css, "".join(nav), "{:,}".format(round(total, -2)), "".join(toc))
foot = """</div></main>
<button class="btn" id="up" aria-label="Back to top">Top</button>
<footer><div class="col"><p>OPSC ASO 2027 · GS Weak Spots 1 · built 28 Dec 2026 from the wrong and skipped answers of GS Mock 12. News facts checked on the web on 28 Dec 2026.</p></div></footer>
<script>
(function(){
var $=function(i){return document.getElementById(i)},nav=$('nav'),btn=$('navbtn'),links=[].slice.call(nav.querySelectorAll('a')),secs=links.map(function(a){return document.querySelector(a.getAttribute('href'))});
btn.onclick=function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)};
links.forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded',false)})});
$('up').onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};
/* hide answers: every question and every row of the last page is covered until it is tapped */
var qb=$('quiz'),items=[].slice.call(document.querySelectorAll('.q,.sheet tbody tr'));
qb.onclick=function(){var on=document.body.classList.toggle('quiz');qb.setAttribute('aria-pressed',on);qb.textContent=on?'Show answers':'Hide answers';
  items.forEach(function(x){x.classList.remove('open');if(on)x.tabIndex=0;else x.removeAttribute('tabindex')})};
function flip(x){if(document.body.classList.contains('quiz'))x.classList.toggle('open')}
items.forEach(function(x){x.addEventListener('click',function(e){if(!e.target.closest('a'))flip(x)});x.addEventListener('keydown',function(e){if(e.target===x&&(e.key==='Enter'||e.key===' ')){e.preventDefault();flip(x)}})});
var cn=$('chapN'),cb=$('chapBar'),cp=$('chapPct');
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
# pen-tablet drawing mode, as in every long guide
page = page.replace("</style></head>", rd("src/tools/ink_draw.css") + "</style></head>", 1)
page = page.replace("</body></html>", "<script>window.ASO_INK_KEY='aso-ink-gsweak1-2027';</script>\n<script>\n" + rd("src/tools/ink_draw.js") + '</script><script src="../../assets/pen-scroll.js?v=8" defer></script>\n</body></html>', 1)
open(OUT, "w", encoding="utf-8").write(page)
left = [m for m in re.findall(r"[^\s<>]*\*[^\s<>]*", re.sub(r"<(script|style).*?</\1>", "", page, flags=re.S))]
print("wrote", OUT, len(page), "bytes;", len(chapters), "sections;", total, "words;", len(sheet), "questions; stray stars:", left)
