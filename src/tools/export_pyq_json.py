"""Export every past question of every paper as plain JSON into pyq-json/.

One file per paper: ga.json, reasoning.json, maths.json, english.json, odia.json.
Shape: {"2018": [{"no": 1, "question": ..., "options": {"A".."D"}, "answer": "A"}, ...], ...}
"no" is the question number printed in the paper (Maths runs 51-100: Paper II, part B).
Only where a question cannot be answered without it:
  "passage": the reading passage (English, Odia)
  "figure":  picture file(s) in pyq-json/figures/ (Reasoning)
"answer" is null where OPSC dropped the question or none of the printed options is right.
Source: pyq/pyq-data.js (made by build_pyq_bank.py), so run that first if the bank changes.
Run from the ASO folder:  python3 src/tools/export_pyq_json.py
"""
import base64, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "pyq/pyq-data.js")
OUT = os.path.join(ROOT, "pyq-json")
FILES = {"ga": "ga", "re": "reasoning", "ma": "maths", "en": "english", "od": "odia"}

text = open(SRC, encoding="utf-8").read()


def grab(name):
    return json.JSONDecoder().raw_decode(text, text.index("," + name + "=") + len(name) + 2)[0]


D, PG, FG = grab("D"), grab("PG"), grab("FG")

# Maths questions whose options our OCR lost: options from the Udyam IAS book.
# The bank keeps the answer as a value; the check below makes sure it is the option we mark.
MA_FIX = {
    (2018, 51): (["1/3", "5/16", "3/8", "41/7280"], "B"),
    (2018, 64): (["x² − 24x + 128 = 0", "x² + 24x + 128 = 0", "x² + 24x − 128 = 0", "None of these"], "A"),
    (2018, 84): (["1/100", "1/50", "1/2", "None of these"], "C"),
    (2018, 85): (["1/5", "1/2", "3/10", "None of the above"], "B"),
    (2018, 89): (["3/11", "4/11", "2/11", "0"], "B"),
    (2018, 90): (["2/3", "3/8", "2/7", "None of these"], "D"),
    (2018, 91): (["5/108", "1/6", "5/18", "4/9"], "D"),
    (2018, 92): (["1/8", "1/12", "1/9", "None of these"], "C"),
    (2018, 94): (["3^(2/n)", "3^((n − 1)/2)", "3^(n/2)", "3^((n + 1)/2)"], "D"),
    (2018, 93): (["60/143", "59/141", "60/141", "59/143"], "A"),
    (2025, 67): (["2", "1", "3", "4"], "B"),
    (2025, 73): (["x²/y³", "x³/y²", "y²/x³", "y³/x²"], "D"),
    (2025, 94): (["Rs. 8 per kg", "Rs. 9 per kg", "Rs. 10 per kg", "Rs. 12 per kg"], "A"),
}

# Questions our scan damaged: wording and options from the Udyam IAS books.
FIX = {
    # the second picture holds option D, redrawn by Udyam from the scan
    ("re", 2015, 47): {"question": "Find the alternative which contains figure (X) as its part.", "D": "Figure D"},
    # option B was lost in our scan; restored, it is the right answer (the passage: a law that punishes the poor)
    ("en", 2018, 67): {"B": "Our laws punish rather than help the poor.", "answer": "B"},
    ("en", 2018, 87): {"A": "I-ii; II-iv; III-v; IV-iii; V-i", "B": "I-i; II-ii; III-iii; IV-v; V-iv",
                 "C": "I-v; II-iii; III-i; IV-ii; V-iv", "D": "I-ii; II-v; III-i; IV-iii; V-iv", "answer": "A"},
    ("en", 2018, 98): {"question": "Pick out the one correct sentence from the following:"},
}

# editor's marks from our transcripts: *italics*, *(Odisha)* tags, `[sic]`, `[rebuilt]`, `[garbled in scan]`
TAG = re.compile(r"^\*\([^)]*\)\*\s*")
MARKS = re.compile(r"\s*`?\[(?:sic|option garbled|garbled|rebuilt|question wording|printed as)[^\]]*\]`?")


def clean(t):
    t = MARKS.sub("", TAG.sub("", NOTE.sub("", t)))
    return t.replace("*", "").replace("`", "").strip()


# GA stems join list lines (statements, List-I/List-II, events to order) with " / ", "•" or "-- with".
# Break them onto new lines only where a list item starts, so "Colour / Colours" stays whole.
MARK = r"(?:\(|\[|List|Codes?\b|Select|Choose|Statement|Assertion|Reason|Column|Which of the (?:above|statements)|[0-9]+[.)]\s|[a-dA-D][.)]\s|[ivxIVX]+[.)]\s)"
ITEM = re.compile(r"(?:(?<=[:?])\s*(?:/|•)\s*)|(?:\s*(?:/|•)\s*(?=" + MARK + r"))")
LEAD = re.compile(r"(?<=:)\s+(?=(?:1|a|i|I)[.)]\s)")          # "Match X: 1. ..." -- list starts after the colon
NOTE = re.compile(r"\s*\([^()]*\b(?:OCR|lost)\b[^()]*\)")       # our scan notes, e.g. "(option letters lost in OCR)"


def ga_lines(s):
    s = LEAD.sub(" / ", s.replace(" -- with ", " / "), count=1)
    return "\n".join(p.strip() for p in ITEM.split(s) if p and p.strip())


shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "figures"))

out = {p: {} for p in FILES}
for d in sorted(D, key=lambda d: (d["p"], d["y"], d["q"])):
    p, y, n = d["p"], d["y"], d["q"]
    s = clean(d["s"])
    if p == "ga":
        s = ga_lines(s)
    opts, ans = [clean(o) for o in d["o"] or []], d["a"] or None
    if (p, y, n) in {("ma",) + k for k in MA_FIX}:
        opts, letter = MA_FIX[(y, n)]
        right = opts["ABCD".index(letter)].replace(" ", "")
        assert ans == letter or ans.replace(" ", "").startswith(right), (y, n, ans)
        ans = letter
    fix = FIX.get((p, y, n), {})
    s = fix.get("question", s)
    opts = [fix.get(k, o) for k, o in zip("ABCD", opts)]
    ans = fix.get("answer", ans)
    q = {"no": n, "question": s}
    if "g" in d:
        q["passage"] = PG[d["g"]]
    if "i" in d:
        names = []
        for k, idx in enumerate(d["i"]):
            head, data = FG[idx].split(",", 1)
            ext = re.search(r"image/(\w+)", head).group(1).replace("jpeg", "jpg").replace("svg+xml", "svg")
            name = "%s-%d-q%d%s.%s" % (FILES[p], y, n, "" if len(d["i"]) == 1 else "-" + "ab"[k], ext)
            raw = base64.b64decode(data) if ";base64" in head else data.encode()
            open(os.path.join(OUT, "figures", name), "wb").write(raw)
            names.append("figures/" + name)
        q["figure"] = names[0] if len(names) == 1 else names
    q["options"] = dict(zip("ABCD", opts))
    q["answer"] = ans
    out[p].setdefault(str(y), []).append(q)

for p, years in out.items():
    for y, qs in years.items():
        for q in qs:
            assert len(q["options"]) == 4, (p, y, q["question"][:60])
            assert q["answer"] in (None, "A", "B", "C", "D"), (p, y, q["answer"])
    path = os.path.join(OUT, FILES[p] + ".json")
    open(path, "w", encoding="utf-8").write(json.dumps(years, ensure_ascii=False, indent=2) + "\n")
    print("wrote", os.path.relpath(path, ROOT), os.path.getsize(path) // 1024, "KB",
          {y: len(qs) for y, qs in years.items()}, "no answer:", sum(q["answer"] is None for qs in years.values() for q in qs))
print("figures:", len(os.listdir(os.path.join(OUT, "figures"))))
