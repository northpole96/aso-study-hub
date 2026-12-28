"""Adds saved attempts and the Not sure button (assets/attempts.js) to every test page listed in index.html (idempotent).
The usual pages keep their code in a closed function, so one line there hands its functions over as window.ASO_T.
Run it after any builder that rewrites test pages: python3 src/tools/add_attempts.py
New mocks from the aso-mock skill already have it (its template, ga/mocks/gs-mock-1.html, carries both lines)."""
import re, os
VERSION = 1   # bump when assets/attempts.js changes
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BRIDGE = ('  /* attempts */ window.ASO_T={key:SK,dur:DUR,st:function(v){if(v!==undefined)st=v;return st},'
          'f:{save:save,render:render,finish:finish,review:review,report:typeof report==="function"?report:null},'
          'hook:function(h){save=h.save;render=h.render;finish=h.finish;review=h.review;clearSave=h.clearSave;if(h.report)report=h.report}};\n')
END = '$("b-again").onclick=function(){ clearSave(); $("b-resume").hidden=true; show("s-start"); };\n'
TAG = re.compile(r'<script src="[^"]*attempts\.js[^"]*" defer></script>\n')
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
pages = sorted(set(re.findall(r'f:"([^"]+)"[^}\n]*?\bk:"', idx)))
n = old = 0
for f in pages:
    p = os.path.join(ROOT, f); t = open(p, encoding="utf-8").read(); s = TAG.sub("", t)
    s = re.sub(r'  /\* attempts \*/ window\.ASO_T=.*\n', "", s)
    if 'id="b-mark"' in s:
        if s.count(END) != 1: raise SystemExit("no hook place in " + f)
        s = s.replace(END, END + BRIDGE)
    elif 'id="mark"' in s and "function results(f)" in s: old += 1
    else: raise SystemExit("unknown kind of test page: " + f)
    pen = s.index('<script src="' + os.path.relpath("assets/pen-scroll.js", os.path.dirname(f)))
    s = s[:pen] + '<script src="%s?v=%d" defer></script>\n' % (os.path.relpath("assets/attempts.js", os.path.dirname(f)), VERSION) + s[pen:]
    if s != t: open(p, "w", encoding="utf-8").write(s); n += 1
print("patched", n, "of", len(pages), "test pages (%d of the oldest kind)" % old)
