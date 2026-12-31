"""Builds odia/practice/suddhi-asuddhi.html: src/tools/suddhi_page.html + every spelling card of the Mac app Odia Anki, which it only reads.
Same question and four options as the app. No tracking, no FSRS, nothing saved (user, 31 Dec 2026). Synonym cards are left out.
Run again after a change to the cards or to suddhi_page.html: python3 src/tools/build_suddhi.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
read = lambda p: open(p, encoding="utf-8").read()
def swap(s, a, b):
    assert s.count(a) == 1, a; return s.replace(a, b)

words, rules, secs = [], [], []
at = lambda l, x: l.index(x) if x in l else (l.append(x), len(l) - 1)[1]
for c in json.loads(read(os.path.expanduser("~/Desktop/Odia/OdiaAnki/cards.json"))):
    if c["deck"] != "suddha": continue
    o = [c["correct"], *c["wrong"]]; assert len(set(o)) == 4, c["id"]
    w = {"o": o}
    if c["answer"] != c["correct"]: w["a"] = c["answer"]
    for part in c["context"].split("\n\n"):
        if part.startswith("ବିଭାଗ: "): w["s"] = at(secs, part[7:])
        elif part.startswith("†"): w["c"] = 1
        else: w["r"] = at(rules, part.split("\n", 1))
    assert "s" in w, c["id"]; words.append(w)

js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
bank = "var RULES=" + js(rules) + ";\nvar SECS=" + js(secs) + ";\nvar WORDS=[\n" + ",\n".join(map(js, words)) + "\n];"
assert "</script" not in bank.lower() and "<!--" not in bank
version = re.search(r"VERSION = (\d+)", read(os.path.join(HERE, "add_pen_scroll.py"))).group(1)
page = swap(read(os.path.join(HERE, "suddhi_page.html")), "<!--PEN-->", '<script src="../../assets/pen-scroll.js?v=' + version + '" defer></script>')
page = swap(swap(page, "/*N*/", str(len(words))), "/*BANK*/", bank)
open(os.path.join(ROOT, "odia/practice/suddhi-asuddhi.html"), "w", encoding="utf-8").write(page)
print("odia/practice/suddhi-asuddhi.html:", len(page.encode()) // 1024, "KB,", len(words), "words,", len(rules), "rules")
