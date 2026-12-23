#!/usr/bin/env python3
"""Build the ranked 500-question banks (all, or the ones named):   python3 src/tools/build_bank500.py [polity] [history]
The line order of a question file is the priority (1 = most likely). Options are shuffled once with a fixed seed."""
import os, sys, json, random, re, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TIERS = ["Learn these first, and revise them in the last week.", "The next facts beside questions already asked.",
         "The rest of the same topics.", "Read these only when the first 400 are done."]
BANKS = {
 "polity": dict(
  out="ga/practice/polity-500.html", key="aso-polity-500", name="Polity 500", eyebrow="Constitution and Governance", tag="2026 news", find="Governor, Article 21, 42nd…",
  lead="These are the 500 polity and governance questions most likely to come in the January 2027 ASO exam. Question 1 is the most likely and question 500 the least. They were picked by reading the official syllabus and the 2018, 2021 and 2025 papers again from the start.",
  note="Each question shows the past question it grew from. The rank is a careful guess from past papers, not a promise.",
  kinds=[["one", "One line"], ["not", "Which is not"], ["state", "Statements and match"]],
  topics=[["fr", "Fundamental Rights"], ["bod", "Constitutional bodies"], ["par", "Parliament and State Legislature"],
          ["exe", "President, PM, Governor"], ["amd", "Amendments"], ["gov", "Governance and civil service"],
          ["jud", "Courts, Emergency, Panchayats"], ["src", "Making and sources"], ["sch", "Schedules, Lists, States"],
          ["pre", "Preamble"], ["dp", "Directive Principles, Duties"], ["ele", "Elections"]]),
 "history": dict(
  out="ga/practice/history-500.html", key="aso-history-500", name="History 500", eyebrow="Modern History and Freedom Struggle", tag="CHECK", find="Curzon, 1919, Kesari…",
  lead="These are the 500 modern history and freedom struggle questions most likely to come in the January 2027 ASO exam. Question 1 is the most likely and question 500 the least. They were picked by reading the official syllabus and the 2018, 2021 and 2025 papers again from the start.",
  note="In 2018 most history questions were one line. In 2021 and 2025 more than half were wrong pairs, statements, match or order questions. This bank follows the newer style. The rank is a careful guess from past papers, not a promise.",
  kinds=[["one", "One line"], ["not", "Which is wrong"], ["state", "Statements"], ["match", "Match"], ["order", "Put in order"]],
  topics=[["adm", "British administration and economy"], ["vic", "Governors-General and Viceroys"], ["conq", "Conquest, treaties, Indian states"],
          ["act", "Acts, 1773 to 1947"], ["asn", "Associations, parties, labour"], ["cong", "Congress and early leaders"],
          ["gan", "Gandhi and mass movements"], ["pres", "Newspapers and books"], ["rev", "Revolt of 1857"], ["soc", "Social and religious reform"],
          ["ina", "Revolutionaries and INA"], ["odi", "Odisha"], ["peas", "Peasant and tribal revolts"], ["road", "1940 to 1947"]]),
}
js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

def build(name):
    b = BANKS[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "src/tools/%s500_questions.py" % name))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    rnd = random.Random(500); D = []
    for n, x in enumerate(m.Q, 1):
        o, a, s = list(x["o"]), x["a"], x["q"]
        assert len(set(o)) == 4 and 0 <= a < 4, s
        kind = x.get("k") or ("state" if s.startswith(("Consider", "Match", "Arrange")) else "not" if re.search(r"\bNOT\b", s) else "one")
        if not s.startswith("Consider"):
            right = o[a]; rnd.shuffle(o); a = o.index(right)
        e = x["e"]
        if s.startswith("Match"):  # name the four right pairs in words
            left = dict(re.findall(r"^([a-d])\. (.*) – (?:i{1,3}|iv)\. ", s, re.M)); right = dict(re.findall(r" – (i{1,3}|iv)\. (.*)$", s, re.M))
            pairs = [c.split("-") for c in o[a].split(", ")]
            if len(left) == len(right) == 4 and all(len(c) == 2 for c in pairs):
                e = "; ".join("%s – %s" % (left[l], right[r]) for l, r in pairs) + ". " + e
        src = ["20%s Q%s" % tuple(c.split("Q")) for c in x["src"].split(",") if c]
        D.append(dict(n=n, t=x["t"], k=kind, q=s, o=o, a=a, e=e, s=src, w=int(x["new"])))
    assert len(D) == 500 and {d["t"] for d in D} == {t[0] for t in b["topics"]} and {d["k"] for d in D} == {k[0] for k in b["kinds"]}
    page = open(os.path.join(ROOT, "src/tools/bank500_template.html"), encoding="utf-8").read()
    for k in ("name", "eyebrow", "lead", "note", "tag", "find", "key"): page = page.replace("__%s__" % k.upper(), b[k])
    page = page.replace("__KINDS__", js(b["kinds"])).replace("__TOPICS__", js(b["topics"])).replace("__DATA__", js(D))
    open(os.path.join(ROOT, b["out"]), "w", encoding="utf-8").write(page)
    print("wrote", b["out"], len(D), "questions; right letter spread", [sum(d["a"] == i for d in D) for i in range(4)])

for name in sys.argv[1:] or BANKS: build(name)
