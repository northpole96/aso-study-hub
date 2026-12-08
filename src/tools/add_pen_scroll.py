"""Adds <script src="…/assets/pen-scroll.js" defer> to every tracked page and fixes its path (idempotent).
The path is worked out from where the page lives (ga/mocks/x.html -> ../../assets/pen-scroll.js).
Run it after any builder that rewrites pages: python3 src/tools/add_pen_scroll.py
Skips ga/guides/study-guide.html (never touched); the hub still injects the script into it when it is opened inside the hub."""
import subprocess, re, os
VERSION = 8   # bump when assets/pen-scroll.js changes: it busts the 10-minute browser cache that made old and new copies mix
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
files = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
TAG = re.compile(r'(src=")[^"]*?pen-scroll\.js(?:\?v=\d+)?(")')
n = 0
for f in files:
    if f.endswith("ga/guides/study-guide.html") or f.startswith("src/"): continue
    p = os.path.join(ROOT, f); t = open(p, encoding="utf-8").read()
    src = os.path.relpath("assets/pen-scroll.js", os.path.dirname(f) or ".") + "?v=%d" % VERSION
    if "pen-scroll.js" in t:
        t2 = TAG.sub(lambda m: m.group(1) + src + m.group(2), t)
    else:
        tag = '<script src="%s" defer></script>' % src
        i = t.lower().rfind("</body>")
        t2 = (t[:i] + tag + "\n" + t[i:]) if i >= 0 else (t.rstrip("\n") + "\n" + tag + "\n")
    if t2 != t: open(p, "w", encoding="utf-8").write(t2); n += 1
print("patched", n, "of", len(files))
