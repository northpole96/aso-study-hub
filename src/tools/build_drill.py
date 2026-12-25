"""Builds ga/practice/drill.html (ASO Drill on the web): src/tools/drill_page.html + the questions of the Mac app, which it only reads.
One plain touch screen: question, options, right or wrong, Back, Next. No tracking and no keys (user, 25 Dec 2026: "do not complicate it").
Run again after a change to the questions or to drill_page.html: python3 src/tools/build_drill.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); UI = os.path.expanduser("~/Desktop/ASO-Drill/ui")
read = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
def swap(s, a, b):
    assert s.count(a) == 1, a; return s.replace(a, b)

bank = read(UI, "bank.js").strip()
assert "</script" not in bank.lower() and "<!--" not in bank
version = re.search(r"VERSION = (\d+)", read(HERE, "add_pen_scroll.py")).group(1)
page = swap(read(HERE, "drill_page.html"), "<!--PEN-->", '<script src="../../assets/pen-scroll.js?v=' + version + '" defer></script>')
page = swap(page, "/*BANK*/", bank)
open(os.path.join(ROOT, "ga/practice/drill.html"), "w", encoding="utf-8").write(page)
print("ga/practice/drill.html:", len(page.encode()) // 1024, "KB,", bank.count('"id":"') - 10, "questions")
