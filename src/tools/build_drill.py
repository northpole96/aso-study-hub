"""Builds ga/practice/drill.html (ASO Drill on the web) from the Mac app's files in ~/Desktop/ASO-Drill/ui, which it only reads.
Web-only parts: drill_web.js (saving in the browser, load and save a copy, links to a topic) and drill_web.css (hub header, narrow screens).
Run again after a change in the Mac app or its questions: python3 src/tools/build_drill.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); UI = os.path.expanduser("~/Desktop/ASO-Drill/ui")
read = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
def swap(s, a, b):
    assert s.count(a) == 1, ("the Mac app changed here, fix build_drill.py", a); return s.replace(a, b)

app = swap(read(UI, "app.js"), "window.webkit && webkit.messageHandlers && webkit.messageHandlers.store", "window.STORE")
app = swap(app, 'if (view !== "all" || !maps.length) return;', 'if (view !== "all" || !maps.length) return;\n'
  '    if (matchMedia("(max-width:1179px)").matches) { ROW = getComputedStyle(maps[0].querySelector(".grid")).gridTemplateColumns.split(" ").length; return; }')
css = re.sub(r"@font-face\{[^}]*\}\n?", "", read(UI, "app.css"))
page = swap(read(UI, "index.html"), '<link rel="stylesheet" href="app.css">',
  '<meta name="description" content="1,750 likely General Awareness questions for the OPSC ASO exam. It tracks what you get right and brings back what you miss.">\n'
  '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">\n'
  "<style>\n" + css + read(HERE, "drill_web.css") + "</style>")
page = swap(page, "</label></header>", '</label><button class="btn" id="savefile" type="button">Save a copy</button><button class="btn" id="loadfile" type="button">Load answers</button>'
  '<input type="file" id="file" accept=".json,application/json" hidden></header>')
js = [read(UI, "bank.js"), read(UI, "engine.js"), read(HERE, "drill_web.js"), app, "DRILL_WEB();"]
assert not any("</script" in x.lower() or "<!--" in x for x in js)
version = re.search(r"VERSION = (\d+)", read(HERE, "add_pen_scroll.py")).group(1)
page = swap(page, '<script src="bank.js"></script><script src="engine.js"></script><script src="app.js"></script>',
  "\n".join("<script>\n" + x.strip() + "\n</script>" for x in js) + '\n<script src="../../assets/pen-scroll.js?v=' + version + '" defer></script>')
out = os.path.join(ROOT, "ga/practice/drill.html"); open(out, "w", encoding="utf-8").write(page)
print("ga/practice/drill.html:", len(page.encode()) // 1024, "KB,", js[0].count('"id":"') - 10, "questions")
