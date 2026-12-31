#!/usr/bin/env python3
"""Build english-vocab-200.pdf: 200 high-probability words in 16 meaning families (31 Dec 2026, user: "make it a pdf").

    python3 src/tools/build_vocab200.py

Text: src/guide/vocab-200.txt (format explained at its top). Look: same as english-vocab-pyq-core.pdf. Needs Google Chrome.
"""
import html, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "english-vocab-200.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return re.sub(r"⟦20(\d\d) Q(\d+)⟧", r'<span class="tag">\1·\2</span>', t)

fam = []
for ln in open(os.path.join(ROOT, "src/guide/vocab-200.txt"), encoding="utf-8"):
    ln = ln.strip()
    if ln.startswith("#CH "): fam.append(dict(title=ln[4:].split("|")[1].strip(), intro="", note="", words=[]))
    elif not ln or ln.startswith("#"): continue
    elif ln.startswith("! "): fam[-1]["note"] = ln[2:]
    elif ln.count("|") == 6: fam[-1]["words"].append([x.strip() for x in ln.split("|")])
    elif "|" in ln: sys.exit("bad row: " + ln)
    else: fam[-1]["intro"] = ln

def tags(s):
    out = ""
    for t in s.split():
        if t == "miss": out += '<span class="tag miss">missed</span>'
        else: out += '<span class="tag">%s</span>' % re.sub(r"^(\d\d|SI)Q?", r"\1·", t)
    return out

def row(w):
    sent = re.sub(r"\*(.+?)\*", r"<b>\1</b>", html.escape(w[5], quote=False))
    opp = "–" if w[4] == "-" else html.escape(w[4])
    return ('<tr><td class="w"><b>%s</b><small>%s</small></td><td class="m">%s<span class="s">%s</span></td><td>%s</td><td>%s</td><td class="g">%s</td></tr>'
            % (w[0], w[1], html.escape(w[2]), sent, html.escape(w[3]), opp, tags(w[6])))

total = sum(len(f["words"]) for f in fam)
asked = sum(1 for f in fam for w in f["words"] if w[6].replace("miss", "").strip())
aso = sum(1 for f in fam for w in f["words"] if re.search(r"\d\d(Q|P)", w[6]))
if total != 200: sys.exit("%d words, not 200" % total)

body = ""
for i, f in enumerate(fam, 1):
    body += ('<section><div class="top"><h2>%d. %s</h2><p class="intro">%s</p></div><table><thead><tr><th class="w">Word</th><th class="m">Meaning and sentence</th><th>Same</th><th>Opposite</th><th class="g">Paper</th></tr></thead><tbody>%s</tbody></table><p class="mix"><span class="lab">Easy to mix up</span>%s</p></section>'
             % (i, html.escape(f["title"]), inline(f["intro"]), "".join(row(w) for w in f["words"]), inline(f["note"])))
az = sorted((w[0], i) for i, f in enumerate(fam, 1) for w in f["words"])
index = "".join('<li><i></i>%s<small>%d</small></li>' % (w, i) for w, i in az)
toc = "".join('<li><small>%02d</small>%s<em></em><small>%d</small></li>' % (i, html.escape(f["title"]), len(f["words"])) for i, f in enumerate(fam, 1))

page = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>200 High-Probability Words · ASO English</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=IBM+Plex+Mono:wght@400;500&display=block">
<style>
@page{size:A4;margin:13mm 12mm 14mm;@bottom-left{content:"ASO English · 200 words";font:7.5pt "IBM Plex Mono",monospace;color:#8a8a90}@bottom-right{content:counter(page) " / " counter(pages);font:7.5pt "IBM Plex Mono",monospace;color:#8a8a90}}
*{box-sizing:border-box}
body{margin:0;font:11.2pt/1.32 "EB Garamond",Georgia,serif;color:#111;-webkit-print-color-adjust:exact}
h1{font-size:25pt;line-height:1.05;font-weight:600;color:#2b4cff;margin:0}
.sub{font:7.5pt "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6e6e73;margin:5pt 0 11pt}
h2{font-size:15pt;line-height:1.2;font-weight:600;color:#2b4cff;margin:0 0 3pt}
p{margin:0 0 6pt}
section{margin-top:17pt}.start+section{break-before:page;margin-top:0}
.top,.mix,tr{break-inside:avoid}.top{break-after:avoid}
.intro{margin-bottom:5pt}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{font:6.8pt "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6e6e73;text-align:left;border-top:1px dashed #2b4cff;padding:3pt 6pt 2pt 0}
td{border-top:1px dashed #c9c9ce;padding:3.4pt 6pt 3.6pt 0;vertical-align:top;overflow-wrap:break-word}
tbody tr:last-child td{border-bottom:1px dashed #c9c9ce}
th.w{width:31mm}th.m{width:auto}th:nth-child(3),th:nth-child(4){width:30mm}th.g{width:15mm;padding-right:0}
td.w b{font-size:12pt;font-weight:700}
td.w small{display:block;font:6.8pt/1.3 "IBM Plex Mono",monospace;color:#6e6e73}
.s{display:block;font-style:italic;color:#4a4a50;font-size:10.4pt;line-height:1.25;margin-top:1pt}
.s b{font-weight:600;color:#111}
td.g{text-align:right;padding-right:0;line-height:1.25}
.tag{display:inline-block;font:7pt/1.45 "IBM Plex Mono",monospace;color:#2b4cff;border:.7px solid #2b4cff;border-radius:1.5px;padding:0 3px;white-space:nowrap;vertical-align:1pt;margin:0 1.5pt}
td.g .tag{margin:0 0 2px 2px}
.miss{color:#b4410b;border-color:#b4410b}
.mix{break-before:avoid;margin:6pt 0 0;padding:5pt 8pt;background:#eef1ff;font-size:10.8pt}
.mix .lab{display:block;font:6.8pt "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#2b4cff;margin-bottom:2pt}
.start table{margin:5pt 0 9pt}.start td{padding:3pt 8pt 3pt 0}
.start h3,.az h3{font:7.5pt "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6e6e73;margin:12pt 0 4pt}
.toc{list-style:none;margin:0;padding:0;columns:2;column-gap:12mm}
.toc li{display:flex;gap:6pt;align-items:baseline;padding:1.6pt 0;break-inside:avoid}
.toc em{flex:1;border-bottom:1px dotted #8a8a90;transform:translateY(-3pt)}
.toc small,.az small{font:7pt "IBM Plex Mono",monospace;color:#6e6e73}
.az{break-before:page;margin-top:0}
.az ul{list-style:none;margin:6pt 0 0;padding:0;columns:5;column-gap:5mm}
.az li{display:flex;align-items:center;gap:4pt;font-size:10.8pt;line-height:1.2;padding:2.3pt 0;break-inside:avoid}
.az li i{width:7pt;height:7pt;border:.8px solid #2b4cff;flex:none}
</style></head><body>
<h1>200 High-Probability Words</h1>
<p class="sub">OPSC ASO 2027 · English, Paper III · vocabulary, synonyms, antonyms</p>
<div class="start">
<p>Every vocabulary question of the four past papers was read for this list. A word is asked in one of three ways: as a blank in a sentence, as a synonym or antonym, or as one word for a meaning.</p>
<table><thead><tr><th style="width:18mm">Paper</th><th style="width:auto">How words were asked</th><th style="width:62mm">Example</th></tr></thead><tbody>
<tr><td><b>2025</b></td><td>about 20 blanks: choose the word that fits the sentence</td><td>a sense of <i>remorse</i> <span class="tag">25·45</span></td></tr>
<tr><td><b>2021</b></td><td>synonyms, antonyms, pairs and two blanks, 13 in all</td><td>opposite of <i>sinister</i> <span class="tag">21·47</span></td></tr>
<tr><td><b>2018</b></td><td>word meanings, word forms, idioms and blanks</td><td>meaning of <i>hoard</i> <span class="tag">18·96</span></td></tr>
<tr><td><b>2015</b></td><td>10 one-word questions and 10 antonyms</td><td>opposite of <i>prodigal</i> <span class="tag">15·76</span></td></tr>
</tbody></table>
<p><b>The same word rarely comes back.</b> Of about 66 different words in the 2025 vocabulary blanks and their options, only 3 had been in the vocabulary questions of an earlier paper. What comes back is the <b>kind</b> of word: mood, character, careful or careless, clear or unclear, agree or refuse. So the 200 words are grouped by meaning. <b>@@ASO@@</b> of them (or a form of them) stood in a past ASO paper, <b>@@SI@@</b> more in the Odisha Police SI paper of 26 December 2026, and <b>@@NEW@@</b> are new words from the same families. No list can promise a word, but this covers the kinds that OPSC asks.</p>
<h3>The marks</h3>
<p><span class="tag">25·47</span> 2025 paper, question 47: the word was the answer, an option or a key word there. &nbsp;<span class="tag">25·P</span> in a passage. &nbsp;<span class="tag">SI·20</span> SI paper, question 20. &nbsp;<span class="tag miss">missed</span> you lost this word in English Mock 09 or 13, so learn it first. No mark = a new word.</p>
<h3>How to use it</h3>
<p>Do one family a day. From 31 December, the 16 families end on 15 January, two days before the exam (17 January, tentative). Read the row, then cover the right side and say the meaning and the opposite. The last page has all 200 words without meanings: use it to test yourself.</p>
<h3>The 16 families and their word counts</h3>
<ol class="toc">@@TOC@@</ol>
</div>
@@BODY@@
<section class="az"><h2>Test yourself: all 200 words</h2><p class="intro">Say the meaning and one opposite, then tick the box. The number is the family, so you can go back and check.</p><ul>@@INDEX@@</ul></section>
</body></html>"""
for k, v in dict(ASO=aso, SI=asked - aso, NEW=total - asked, TOC=toc, BODY=body, INDEX=index).items(): page = page.replace("@@%s@@" % k, str(v))
with tempfile.TemporaryDirectory() as d:
    src = os.path.join(d, "v.html"); open(src, "w", encoding="utf-8").write(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000", "--user-data-dir=" + os.path.join(d, "p"),
                    "--print-to-pdf=" + OUT, "file://" + src], check=True, capture_output=True, timeout=120)
print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB;", total, "words;", aso, "from ASO papers,", asked - aso, "SI only,", total - asked, "new")
