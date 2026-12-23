#!/usr/bin/env python3
"""Build ga/practice/polity-500.html from polity500_questions.py:   python3 src/tools/build_polity500.py
The line order of the question file is the priority (1 = most likely). Options are shuffled once with a fixed seed."""
import os, json, random, re, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("p5", os.path.join(ROOT, "src/tools/polity500_questions.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
TOPICS = [["fr", "Fundamental Rights"], ["bod", "Constitutional bodies"], ["par", "Parliament and State Legislature"],
          ["exe", "President, PM, Governor"], ["amd", "Amendments"], ["gov", "Governance and civil service"],
          ["jud", "Courts, Emergency, Panchayats"], ["src", "Making and sources"], ["sch", "Schedules, Lists, States"],
          ["pre", "Preamble"], ["dp", "Directive Principles, Duties"], ["ele", "Elections"]]
rnd = random.Random(500); D = []
for n, x in enumerate(m.Q, 1):
    o, a, s = list(x["o"]), x["a"], x["q"]
    assert len(set(o)) == 4 and 0 <= a < 4, s
    kind = "state" if s.startswith(("Consider", "Match", "Arrange")) else "not" if re.search(r"\bNOT\b", s) else "one"
    if not s.startswith("Consider"):
        right = o[a]; rnd.shuffle(o); a = o.index(right)
    src = ["20%s Q%s" % tuple(c.split("Q")) for c in x["src"].split(",") if c]
    D.append(dict(n=n, t=x["t"], k=kind, q=s, o=o, a=a, e=x["e"], s=src, w=int(x["new"])))
assert len(D) == 500 and {d["t"] for d in D} == {t[0] for t in TOPICS}
page = open(os.path.join(ROOT, "src/tools/polity500_template.html"), encoding="utf-8").read()
js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = page.replace("__DATA__", js(D)).replace("__TOPICS__", js(TOPICS))
open(os.path.join(ROOT, "ga/practice/polity-500.html"), "w", encoding="utf-8").write(page)
print("wrote", len(D), "questions; right letter spread", [sum(d["a"] == i for d in D) for i in range(4)])
