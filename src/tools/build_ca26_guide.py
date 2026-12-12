#!/usr/bin/env python3
"""Build ga/guides/ca-jan-nov-2026.html: current affairs Jan–Nov 2026, ranked by how likely they are to come.

    python3 src/tools/build_ca26_guide.py      (then python3 src/tools/add_pen_scroll.py)

Inputs
  src/tools/ca26_pyq_tags.py      every current-affairs question of the 2018/2021/2025 GA papers, tagged (chapter 1)
  src/guide/ca26/*.txt            the researched items, one file per area, in this format:
      # Chapter name
      ## Sub-heading
      ### Item title
      when: Mar 2026
      tier: A | B | C
      check: no | yes – what is unsure
      what: … / facts: a · b · c / family: … / likely: stem [Ans: x] / src: url | url
Chapters follow the trend-weighted share of each type in the past papers (2018 x0.5, 2021 x1, 2025 x2).
"""
import html, os, re, sys, collections
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src", "tools"))
import ca26_pyq_tags as T

OUT = os.path.join(ROOT, "ga/guides/ca-jan-nov-2026.html")
SRC = os.path.join(ROOT, "src", "guide", "ca26")
YW = {2018: 0.5, 2021: 1.0, 2025: 2.0}

# chapter id, title, files, past-paper types it covers
CHAPTERS = [
    ("defence", "Defence and internal security", ["defence-a.txt", "defence-b.txt"], ["def"]),
    ("world", "International affairs and organisations", ["international.txt"], ["intl"]),
    ("reports", "Reports, indices and the economy", ["reports-economy.txt"], ["rep", "eco"]),
    ("envsci", "Environment, science and space", ["environment-science.txt"], ["env", "sci"]),
    ("govt", "Schemes, laws, courts and days", ["schemes-days.txt"], ["sch", "day", "jud"]),
    ("odisha", "Odisha", ["odisha.txt"], ["odi"]),
    ("people", "Awards, sports, books and people", ["awards-sports.txt"], ["awd", "spo", "book", "app"]),
]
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

def parse(path):
    """-> list of (subheading, item dict)"""
    out, sub = [], ""
    if not os.path.exists(path):
        return out
    cur, last = None, None
    for raw in open(path, encoding="utf-8").read().split("\n"):
        ln = raw.rstrip()
        if ln.startswith("### "):
            cur = {"title": ln[4:].strip()}
            out.append((sub, cur)); last = None; continue
        if ln.startswith("## "):
            sub = ln[3:].strip(); cur = None; continue
        if ln.startswith("# ") or not ln.strip():
            continue
        if cur is None:
            continue
        m = re.match(r"^(when|tier|check|what|facts|family|likely|src):\s*(.*)$", ln.strip())
        if m:
            last = m.group(1); cur[last] = m.group(2).strip()
        elif last:
            cur[last] += " " + ln.strip()
    for _, it in out:
        t = (it.get("tier", "B").strip()[:1] or "B").upper()
        it["tier"] = t if t in "ABC" else "B"
        c = it.get("check", "no").strip()
        it["chk"] = "" if re.match(r"^no\b", c, re.I) or not c else re.sub(r"^yes\s*[–—:-]*\s*", "", c, flags=re.I) or "not confirmed"
        it["ym"] = month_of(it.get("when", ""))
    return out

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

# ------------------------------------------------------------------ chapter 1: the past papers
def analysis():
    cnt = {y: collections.Counter(t for _, t, _, _, _ in qs) for y, qs in T.Q.items()}
    tot = {y: len(qs) for y, qs in T.Q.items()}
    w = {k: sum(cnt[y][k] * YW[y] for y in T.Q) for k, _ in T.TYPES}
    wt = sum(w.values())
    parts = []
    parts.append("<p>Before collecting 2026 news, every past paper was read again, question by question. A question was "
                 "counted as current affairs when it rests on news (a new exercise, a theme, a rank, a launch). Static "
                 "questions such as history, polity and fixed dates were left out. The result is below. It decides how "
                 "much space each kind of news gets in this guide.</p>")
    parts.append('<div class="tw"><table class="t"><thead><tr><th>Paper</th><th class="num">Current affairs</th><th>Held</th></tr></thead><tbody>'
                 + "".join('<tr><td>%d paper</td><td class="num">%d of 100</td><td>%s</td></tr>' % (y, tot[y], T.EXAM[y]) for y in T.Q)
                 + "</tbody></table></div>")
    parts.append("<p>So about one question in three is current affairs, every time. The mix inside that third has changed a lot.</p>")
    parts.append('<h3><span class="h3n">1.1</span>What kind of news is asked</h3>')
    rows = ""
    order = sorted(T.TYPES, key=lambda kv: -w[kv[0]])
    for k, name in order:
        a, b, c = cnt[2018][k], cnt[2021][k], cnt[2025][k]
        avg = (a + b) / 2
        trend = ("gone" if c == 0 and b == 0 else "rising" if c >= 2 and c >= b and c > avg * 1.3
                 else "falling" if c < avg * 0.7 else "steady")
        share = 100 * w[k] / wt
        rows += '<tr><td>%s</td><td class="num">%d</td><td class="num">%d</td><td class="num">%d</td><td>%s</td><td class="num">%.0f%%</td></tr>' % (
            esc(name), a, b, c, trend, share)
    rows += '<tr><td><strong>Total</strong></td><td class="num"><strong>%d</strong></td><td class="num"><strong>%d</strong></td><td class="num"><strong>%d</strong></td><td></td><td class="num"><strong>100%%</strong></td></tr>' % (
        tot[2018], tot[2021], tot[2025])
    parts.append('<div class="tw"><table class="t"><thead><tr><th>Type</th><th class="num">2018</th><th class="num">2021</th><th class="num">2025</th><th>Trend</th><th class="num">Weight</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    parts.append("<p><strong>Weight</strong> is each type's share after giving the newest paper more say: 2025 counts twice, "
                 "2021 once and 2018 half. This follows the trend instead of the plain average.</p>")
    d = cnt
    parts.append("<p>Three things stand out. First, <strong>defence has taken over</strong>: %d questions in 2018, %d in 2021 "
                 "and %d in 2025, so 2025 had more defence questions than any other two types together. Defence is its own "
                 "syllabus item (h), and the setter now reads defence news closely: exercise editions, air bases, "
                 "which country stayed out, a missile's type and range. Second, the old \"who won what\" questions "
                 "have <strong>almost disappeared</strong>. Awards, sports, books and appointments gave %d questions in 2018, "
                 "%d in 2021 and %d in 2025. Third, <strong>Odisha news is small</strong>: %d, %d and %d questions. "
                 "Odisha is asked heavily in the static part (rivers, hills, minerals), not in current affairs.</p>" % (
                     d[2018]["def"], d[2021]["def"], d[2025]["def"],
                     sum(d[2018][k] for k in ("awd", "spo", "book", "app")),
                     sum(d[2021][k] for k in ("awd", "spo", "book", "app")),
                     sum(d[2025][k] for k in ("awd", "spo", "book", "app")),
                     d[2018]["odi"], d[2021]["odi"], d[2025]["odi"]))
    # styles
    parts.append('<h3><span class="h3n">1.2</span>How the questions are asked</h3>')
    st = {y: collections.Counter(s for _, _, _, s, _ in qs) for y, qs in T.Q.items()}
    rows = "".join('<tr><td>%s</td><td class="num">%d</td><td class="num">%d</td><td class="num">%d</td></tr>' % (
        esc(T.STYLE[s]), st[2018][s], st[2021][s], st[2025][s]) for s in ["one", "stmt", "notc", "match", "theme"])
    rows += '<tr><td><strong>Total</strong></td><td class="num"><strong>%d</strong></td><td class="num"><strong>%d</strong></td><td class="num"><strong>%d</strong></td></tr>' % (tot[2018], tot[2021], tot[2025])
    parts.append('<div class="tw"><table class="t"><thead><tr><th>Style</th><th class="num">2018</th><th class="num">2021</th><th class="num">2025</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    parts.append("<p>In 2018 not one current-affairs question used statements. In 2025, %d did, %d of them on defence. "
                 "A statement question needs the details, not just the headline. This guide gives each item a "
                 "<em>Facts</em> line with the edition, venue, partner, numbers and firsts.</p>" % (
                     st[2025]["stmt"], sum(1 for _, k, _, s, _ in T.Q[2025] if s == "stmt" and k == "def")))
    # age
    parts.append('<h3><span class="h3n">1.3</span>How old the news was on exam day</h3>')
    ages = collections.Counter()
    for _, _, m, _, _ in T.Q[2025]:
        if m:
            y, mo = map(int, m.split("-"))
            ages[(2025 - y) * 12 + 11 - mo] += 1
    known = sum(ages.values())
    band = collections.OrderedDict([("4–6 months", (4, 6)), ("7–9 months", (7, 9)), ("10–12 months", (10, 12)), ("over a year", (13, 99))])
    rows = ""
    for name, (lo, hi) in band.items():
        n = sum(v for k, v in ages.items() if lo <= k <= hi)
        rows += '<tr><td>%s</td><td class="num">%d</td><td><span class="bar-v" style="width:%dpx"></span></td></tr>' % (name, n, n * 12)
    rows += '<tr><td><strong>Dated questions</strong></td><td class="num"><strong>%d</strong></td><td></td></tr>' % known
    parts.append("<p>The 2025 paper was held on 9 November 2025. Of its %d current-affairs questions, %d can be dated to a month:</p>" % (tot[2025], known))
    parts.append('<div class="tw"><table class="t"><thead><tr><th>Age on exam day</th><th class="num">Questions</th><th>Spread</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    parts.append("<p>The newest dated items were from May 2025, about six months before the exam. So the paper is set "
                 "months ahead, and very little from the last five months came. Move that pattern to an exam around "
                 "<strong>17 January 2027</strong>: the richest months are about <strong>January to September 2026</strong>, most of all "
                 "February to August, and October–November 2026 is less likely. Older items can still come. Earth Day's <em>previous</em> year's theme was asked "
                 "in 2025, and one 2023 rescue too. So this guide covers January to November 2026, and every item from "
                 "February to August starts with a higher tier.</p>")
    parts.append('<h3><span class="h3n">1.4</span>The examiner repeats</h3><ul>%s</ul>' % "".join(
        "<li><strong>%s</strong>: %s</li>" % (esc(a), esc(b)) for a, b in T.REPEATS))
    parts.append("<p>Yearly events come back with a new edition: exercises, themes of days, summits, indices. "
                 "Every one of these that happened in 2026 is in this guide.</p>")
    return "".join(parts), w, wt

# ------------------------------------------------------------------ build
an_html, w, wt = analysis()
chapters = []   # (id, title, eyebrow, html, items)
chapters.append(("pyq", "What the past papers ask", "Analysis · 2018, 2021, 2025", an_html, []))

all_items = []
plan_rows = ""
n = 0
for cid, title, files, types in CHAPTERS:
    items = []
    for f in files:
        items += parse(os.path.join(SRC, f))
    # merge sub-headings in first-seen order; inside each, sort by month
    subs = collections.OrderedDict()
    for sub, it in items:
        subs.setdefault(sub or "News", []).append(it)
    share = 100 * sum(w[k] for k in types) / wt
    tiers = collections.Counter(it["tier"] for _, it in items)
    body = ('<div class="eyebrow" style="margin-top:14px">Past-paper weight <b>%.0f%%</b> · %d items · A %d · B %d · C %d</div>' % (
        share, len(items), tiers["A"], tiers["B"], tiers["C"]))
    k = len(chapters) + 1
    for j, (sub, its) in enumerate(subs.items(), 1):
        its.sort(key=lambda it: (it["ym"], "ABC".index(it["tier"])))
        body += '<h3><span class="h3n">%d.%d</span>%s</h3>' % (k, j, esc(sub))
        for it in its:
            n += 1
            it["num"] = n; it["ch"] = title
            body += item_html(it, n)
            all_items.append(it)
    if not items:
        body += "<p><em>This chapter is still being researched.</em></p>"
    plan_rows += '<tr><td>%s</td><td class="num">%.0f%%</td><td class="num">%d</td><td class="num">%d</td></tr>' % (
        esc(title), share, len(items), tiers["A"])
    chapters.append((cid, title, "News · Jan–Nov 2026", body, items))

tot_items = len(all_items)
tot_A = sum(1 for it in all_items if it["tier"] == "A")
plan = ('<h3><span class="h3n">1.5</span>How this guide shares its space</h3>'
        '<div class="tw"><table class="t"><thead><tr><th>Chapter</th><th class="num">Weight</th><th class="num">Items</th><th class="num">Tier A</th></tr></thead><tbody>%s'
        '<tr><td><strong>Total</strong></td><td class="num"><strong>100%%</strong></td><td class="num"><strong>%d</strong></td><td class="num"><strong>%d</strong></td></tr></tbody></table></div>'
        '<p>Each item has a tier. <strong>A</strong> (very likely) is a type the paper asks again and again, a headline, '
        'a first or a record, or a new edition of something already asked. <strong>B</strong> is possible. '
        '<strong>C</strong> is background. Use the buttons at the top to see only A, or A and B, for fast revision. '
        'Items that rest on one report, or on sources that disagree, carry a <span class="chk">CHECK</span> tag.</p>') % (plan_rows, tot_items, tot_A)
cid, t0, e0, h0, _ = chapters[0]
chapters[0] = (cid, t0, e0, h0 + plan, [])

# quick sheet of tier A
q = '<p>Every tier-A item in one line, in chapter order. Read it in the last week.</p>'
for cid, title, files, types in CHAPTERS:
    its = [it for it in all_items if it["ch"] == title and it["tier"] == "A"]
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
<p class="dropcap">This guide was built in two steps. First, all three past General Awareness papers were read again to see what kind of current affairs OPSC asks, how it asks, and how old the news is. Then 2026 news was collected month by month from January to November, with each fact checked on two sites where possible. Space follows the past papers: defence gets the most, because 2025 had 13 defence questions; Odisha news gets a small share, because only 3 Odisha news questions came in three papers.</p>
<div class="stats"><span class="count">%d items</span><span class="count">%d tier A</span><span class="count">%d chapters</span><span class="count">about %s words</span></div>
<div class="toc"><div class="tochead"><h2>Table of Contents.</h2><span class="line"></span><span class="r"><span>%d</span> chapters</span></div><ol class="toclist">%s</ol></div>
<div class="filt" role="group" aria-label="Show tiers"><span class="lab">Show</span><button class="btn" data-f="" aria-pressed="true">All</button><button class="btn" data-f="fAB" aria-pressed="false">A + B</button><button class="btn" data-f="fA" aria-pressed="false">A only</button></div>
""" % (css, "".join(nav), tot_items, tot_A, len(chapters), "{:,}".format(round(total_words, -2)), len(chapters), "".join(toc))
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
