#!/usr/bin/env python3
"""pyq/reasoning-all-years.html: every Reasoning past question (2015, 2018, 2021, 2025) on one page, tagged by year, pictures inside.

Data: pyq/pyq-data.js (made by build_pyq_bank.py). The Udyam book, where that text comes from, changed some printed
questions so that its answers work, and slipped hints into others. FIX puts back what the paper printed (checked against
the 2021 scan and the 2018 and 2025 OCR text; there is no scan of 2015). 2021 notes are our own, from the transcript.
The page is one standalone file: pictures, fonts and the pen-scroll script are all inside it, nothing is loaded.
Run: python3 src/tools/build_reasoning_pyqs.py"""
import json, re, io, base64, html
from fontTools import subset
from fontTools.ttLib import TTFont
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
raw = (ROOT / "pyq/pyq-data.js").read_text(encoding="utf-8")
dec = json.JSONDecoder()
def grab(mark): return dec.raw_decode(raw, raw.index(mark) + len(mark))[0]
Q = [d for d in grab(",D=") if d["p"] == "re"]; T = grab(",T="); FG = grab(",FG=")
assert len(Q) == 200
IX = {(d["y"], d["q"]): d for d in Q}

EXAM = {2025: "9 November 2025", 2021: "27 August 2022", 2018: "20 January 2019", 2015: "special recruitment of 2015-16"}
ORDER = ["ser", "cod", "rnk", "ana", "ari", "dir", "rel", "cub", "grp", "mir", "nvs", "emb"]
NAME = {k: T["re:" + k] for k in ORDER}
NAME.update(rnk="Ranking and dictionary order", grp="Grouping and counting figures", mir="Mirror and water images", cub="Cubes, dice and folding")

# ---- 2021 notes: our own, from the transcript (figure questions we had not solved keep the book's note)
t21 = (ROOT / "src/pyq/OPSC-ASO-2021-Reasoning-Maths-Paper-II.md").read_text(encoding="utf-8")
for n in range(1, 51):
    m = re.search(r"(?ms)^\*\*%d\.\*\*.*?^\*\*Answer:?\s*([^*]*?)\*\*\s*[—-]?\s*(.*?)$" % n, t21)
    if m and m.group(1).strip() in "ABCD" and "Check" not in m.group(2):
        assert m.group(1).strip() == IX[(2021, n)]["a"] or n == 17, n
        IX[(2021, n)]["w"] = m.group(2).strip()
        IX[(2021, n)]["own"] = 1

CUBE = "One hundred and twenty five cubes of the same size are arranged in the form of a cube on a table. Then a column of five cubes is removed from each of the four corners. All the exposed faces of the rest of the solid (except the face touching the table) are coloured red."
FAMILY = IX[(2021, 18)]["s"].split(" What is the relationship")[0]
W21, W25 = "These questions are based on five words given below:\nTHE   MOD   CPU   RAM   SHE", "These questions are based on five words given below:\nLAP   BUT   CAR   SON   HID"
WRONG = "One term in the following number series is wrong. Find out the wrong term."
# dir = shared directions, s = question, o = options, a = key, w = note, c = CHECK
FIX = {
 (2015, 47): dict(s="Find the alternative which contains figure (X) as its part.", o=["Figure A", "Figure B", "Figure C", "Figure D"], c=1,
    w="In D the two outer curved arrows are unbroken and have an arrowhead at both ends, exactly like X. The small curves and dots inside are only extra marks. CHECK: option D is shown as the Udyam book redrew it, because its print was faulty."),
 (2015, 48): dict(s="Find the alternative which contains figure (X) as its part."),
 (2015, 49): dict(s="Find the alternative which contains figure (X) as its part."),
 (2015, 50): dict(s="Find the alternative which contains figure (X) as its part."),
 (2018, 5): dict(o=["Landslides", "Strains", "Resistances", "Volcanoes"], a="B", c=1,
    w="CHECK: the paper has a misprint. The usual question says Taseometer, an instrument that measures strains, just as seismography records earthquakes. A tachometer measures the speed of rotation, and that is not among the options. So B is the intended answer."),
 (2018, 17): dict(s="In a certain code language, ‘134’ means ‘good and tasty’; ‘478’ means ‘see good pictures’ and ‘729’ means ‘pictures and faint’. Which of the following digits stands for ‘see’?",
    w="134 and 478 share the word good and the digit 4, so good = 4. 478 and 729 share pictures and the digit 7, so pictures = 7. The digit left in 478 is 8, so see = 8. (The third code should be 719 for ‘and’ to match, but the answer does not change.)"),
 (2018, 37): dict(w=IX[(2018, 37)]["w"].removeprefix("64. ") + " (The question line itself is missing in the scan text we have; it is taken from the Udyam book.)"),
 (2018, 39): dict(s="How many meaningful English words can be formed with the letters ESRO using each letter only once in each word?", o=["None", "One", "Two", "Three"], a="C", c=1,
    w="CHECK: the usual exam key is Two (ROSE and SORE). Some keys add EROS and say Three. ORES and ROES are real words too, so no option is fully right."),
 (2021, 3): dict(dir=CUBE, s="How many small cubes are there in the solid after the removal of the columns?"),
 (2021, 4): dict(dir=CUBE, s="How many cubes do not have any coloured face?"),
 (2021, 5): dict(dir=CUBE, s="How many cubes have only one red face?"),
 (2021, 8): dict(o=["29", "38", "40", "35"], a="", c=1,
    w="CHECK: the figure has 45 triangles, and 45 is not among the printed options, so the question is faulty. Count: 7 in each wing, 24 inside the middle rectangle, and 7 that cross from the wings into the middle: 7 + 7 + 24 + 7 = 45. We checked this count by computer."),
 (2021, 15): dict(s="How is ‘sure’ written in a code language?\nI. ‘he is sure’ is written as ‘ja ha ma’ in that code language.\nII. ‘is she sure’ is written as ‘ka ja ma’ in that code language.", o=["Ja", "Ja or ma", "Ma", "Ha"]),
 (2021, 17): dict(a="B", c=1, w="Number the letters backwards from Z = 2 (Z = 2, Y = 3 … A = 27), add them and multiply by 6. ZIP: 2 + 19 + 12 = 33, × 6 = 198. ZAP: 2 + 27 + 12 = 41, × 6 = 246. VIP: 6 + 19 + 12 = 37, × 6 = 222. CHECK: the Udyam book says 174 (A), but it has to subtract the middle letter to get there."),
 (2021, 18): dict(dir=FAMILY, s="What is the relationship between Aman and Nidhi?"),
 (2021, 19): dict(dir=FAMILY, s="How is Komal related to Deepti?"),
 (2021, 20): dict(dir=FAMILY, s="Which of the following is true?"),
 (2021, 29): dict(o=["Reveal", "Extol", "Recognise", "Calumniate"]),
 (2021, 30): dict(s=WRONG + "\n1, 3, 12, 25, 48", w="Leave out the first 1. The rest are 3 times the squares: 3 × 1 = 3, 3 × 4 = 12, 3 × 9 = 27, 3 × 16 = 48. So 25 is wrong; it should be 27."),
 (2021, 41): dict(dir=W21, s="If the third alphabet in each of the word is changed to the next alphabet in English alphabetical order, how many words thus formed have more than two vowel?"),
 (2021, 42): dict(dir=W21, s="If the given words are arranged in the order as they would appear in the English dictionary from left to right, which of the following will be the fourth from the left?", o=["THE", "MOD", "CPU", "RAM"], a="", c=1,
    w="CHECK: the order is CPU, MOD, RAM, SHE, THE. The fourth word from the left is SHE, which is not among the printed options, so the question is faulty. If the paper meant fourth from the right, the answer is MOD (B)."),
 (2025, 7): dict(s="Find the missing figure in the series from the Answer figures.",
    w="From the second figure on, the dot jumps between two opposite parts: lower right, upper left, lower right. So it comes next at the upper left, as in figure 3."),
 (2025, 25): dict(s="Select the option in which the numbers are related in the same way as the numbers of the following set, (18, 6, 216):"),
 (2025, 27): dict(dir=W25, s="If the second alphabet in each of the word is changed to the next alphabet in the English alphabetic order, how many words having no vowels will be formed?"),
 (2025, 28): dict(dir=W25, s="If the given words are arranged in the order as they would appear in the English dictionary from left to right, which of the following will be the fourth from the right?"),
 (2025, 46): dict(s="Group the given figures into three classes using each figure only once.", w="Look only at the outer shape. Triangles: 2, 6, 9. Rectangles: 1, 5, 7. Circles: 3, 4, 8."),
 (2025, 49): dict(s=WRONG + "\n1, 3, 12, 25, 48", w="Leave out the first 1. The rest are 3 times the squares: 3 × 1 = 3, 3 × 4 = 12, 3 × 9 = 27, 3 × 16 = 48. So 25 is wrong; it should be 27."),
}
for n in (12, 13): FIX[(2025, n)] = dict(s="Find out the alternative figure which contains figure (X) as its part.")
for k, v in FIX.items(): IX[k].update(v)
for k, v in FIX.items():
    if "w" in v: IX[k]["own"] = 1
# same question asked again (compared by text and options; the TARAIN and MOTHER types by eye)
SAME = [((2015, 9), (2018, 4)), ((2018, 42), (2021, 46)), ((2021, 10), (2021, 43)), ((2021, 30), (2025, 49)), ((2021, 37), (2025, 29))]
for a, b in SAME: IX[a].setdefault("same", []).append(b); IX[b].setdefault("same", []).append(a)

def picture(i):
    """Scan greys and show-through go white, lines go dark; 16 greys keep the file small."""
    im = Image.open(io.BytesIO(base64.b64decode(FG[i].split(",", 1)[1]))).convert("L")
    lo, hi = (40, 95) if i == 21 else (60, 175)      # 21 (2018 Q27) has text from the back of the sheet showing through
    im = im.point([0 if v <= lo else 255 if v >= hi else round((v - lo) * 255 / (hi - lo)) for v in range(256)])
    if i == 21:                                       # then drop every speck, keep only the drawn lines
        px, (W, H), seen = im.load(), im.size, set()
        for x0 in range(W):
            for y0 in range(H):
                if px[x0, y0] >= 200 or (x0, y0) in seen: continue
                blob, todo = [], [(x0, y0)]; seen.add((x0, y0))
                while todo:
                    x, y = todo.pop(); blob.append((x, y))
                    for u in range(max(0, x - 1), min(W, x + 2)):
                        for v in range(max(0, y - 1), min(H, y + 2)):
                            if px[u, v] < 200 and (u, v) not in seen: seen.add((u, v)); todo.append((u, v))
                if len(blob) < 150:
                    for q in blob: px[q] = 255
    box = im.point(lambda v: 255 if v < 128 else 0).getbbox()
    if box: im = im.crop((max(0, box[0] - 6), max(0, box[1] - 6), min(im.width, box[2] + 6), min(im.height, box[3] + 6)))
    w, h = im.size; b = io.BytesIO(); im.quantize(16).save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), w, h

E = lambda s: html.escape(s, quote=False)
def note(d):
    w = re.sub(r"\s+", " ", d["w"]).strip()
    if not d.get("own"):      # the book starts its note with the answer again
        for lead in sorted([o for o in d["o"]] + ["Figure 1", "Figure 2", "Figure 3", "Figure 4", "1", "2", "3", "4"], key=len, reverse=True):
            if w.lower().startswith(lead.lower() + ". "): w = w[len(lead) + 2:]; break
    w = w.replace("dis tinguish", "distinguish").replace(" .", ".").replace(" ,", ",").strip()
    # sums that stood on separate lines in the book run together: put a semicolon back between them
    w = re.sub(r"(= [^\s;.,]+) (?=(?:\d*[A-Za-z]?|\d+[²³]?) [×+−÷=] )", r"\1; ", w)
    w = re.sub(r"CHECK: (\w)", lambda m: "CHECK: " + m.group(1).upper(), w)
    return E(w).replace("CHECK:", '<b class="chk">Check</b>')
def stem(s):
    s = re.sub(r"(the same pattern continues\.) ", r"\1\n", s)
    s = re.sub(r"(Find out the wrong term\.) (?=\d)", r"\1\n", s)
    s = re.sub(r"(missing number in the series:) ", r"\1\n", s)
    return E(s.strip())

def card(d):
    y, q, t = d["y"], d["q"], d["t"][3:]
    figs = ""
    for i in d.get("i", []):
        u, w, h = picture(i)
        if (y, q) == (2015, 47) and i == d["i"][1]: w, h = round(w * .42), round(h * .42)
        figs += '<img src="%s" width="%d" height="%d" alt="Figure for %d question %d" style="width:%dpx">' % (u, w, h, y, q, round(w * 1.25))
    same = "".join('<a class="same" href="#q%d-%d">Same as %d Q%d</a>' % (a, b, a, b) for a, b in d.get("same", []))
    ops = "".join('<button type="button" class="o" data-l="%s"><b>%s</b><span>%s</span></button>' % ("ABCD"[k], "ABCD"[k], E(o)) for k, o in enumerate(d["o"]))
    ans = "Answer: " + d["a"] if d["a"] else "No option is right"
    return ('<article class="q" id="q%d-%d" data-y="%d" data-t="%s" data-f="%d" data-a="%s">'
            '<div class="m"><span class="yr">%d</span><span>Q%d</span><span class="tp">%s</span>%s%s</div>%s<div class="s">%s</div>%s<div class="ops">%s</div>'
            '<button type="button" class="sh">Show answer</button><div class="w" hidden><b class="an">%s</b> %s</div></article>'
            % (y, q, y, t, 1 if figs else 0, d["a"], y, q, E(NAME[t]), same, '<span class="chk">Check</span>' if d["c"] else "",
               '<div class="dir">%s</div>' % E(d["dir"]) if d.get("dir") else "", stem(d["s"]), '<div class="fg">%s</div>' % figs if figs else "", ops, ans, note(d)))

YEARS = [2025, 2021, 2018, 2015]
cnt = lambda y, t: sum(1 for d in Q if d["y"] == y and d["t"] == "re:" + t)
rows = "".join('<tr><th>%s</th>%s<td>%d</td></tr>' % (E(NAME[t]), "".join('<td>%s</td>' % ('<button type="button" class="n" data-y="%d" data-t="%s">%d</button>' % (y, t, cnt(y, t)) if cnt(y, t) else "·") for y in YEARS), sum(cnt(y, t) for y in YEARS)) for t in ORDER)
nf = sum(1 for d in Q if d.get("i")); nc = sum(1 for d in Q if d["c"])
body = "".join('<section data-y="%d"><h2 id="y%d"><span class="yr">%d</span> Reasoning paper<small>Q1 to Q50 · exam: %s</small></h2>%s</section>'
               % (y, y, y, EXAM[y], "".join(card(IX[(y, q)]) for q in range(1, 51))) for y in YEARS)
page = (ROOT / "src/tools/reasoning_pyqs_template.html").read_text(encoding="utf-8")
for k, v in dict(ROWS=rows, BODY=body, NF=nf, NC=nc, YB="".join('<button type="button" data-y="%d">%d</button>' % (y, y) for y in YEARS),
                 TO="".join('<option value="%s">%s</option>' % (t, E(NAME[t])) for t in ORDER)).items():
    page = page.replace("__%s__" % k, str(v))
FONTS = ROOT / "ios/ios-stories/ASOStories/Fonts"
chars = set(re.sub(r"base64,[^\"]+", "", page)) | set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
def font(fam, weight, name):
    f = TTFont(FONTS / name); o = subset.Options(); o.flavor = "woff2"; o.layout_features = ["kern", "liga", "ccmp", "locl", "mark"]
    s = subset.Subsetter(o); s.populate(text="".join(chars)); s.subset(f); f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return '@font-face{font-family:"%s";font-weight:%d;src:url(data:font/woff2;base64,%s) format("woff2")}' % (fam, weight, base64.b64encode(b.getvalue()).decode())
page = page.replace("__FONTS__", "\n".join([font("EB Garamond", 400, "EBGaramond-Regular.ttf"), font("IBM Plex Mono", 400, "IBMPlexMono-Regular.ttf"), font("IBM Plex Mono", 500, "IBMPlexMono-Medium.ttf")]))
page = page.replace("__PEN__", (ROOT / "assets/pen-scroll.js").read_text(encoding="utf-8").strip())
assert not re.search(r"""(src|href)=["'](?!data:|#)|url\((?!data:)|@import""", page), "loads something from outside"
assert not re.search(r"__(FONTS|PEN|ROWS|BODY|NF|NC|YB|TO)__", page), "unfilled mark"
(ROOT / "pyq/reasoning-all-years.html").write_text(page, encoding="utf-8")
print(len(Q), "questions,", nf, "with pictures,", nc, "CHECK,", len(page) // 1024, "KB; no key:", [(d["y"], d["q"]) for d in Q if not d["a"]])
