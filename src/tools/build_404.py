"""Write 404.html from assets/old-paths.js. GitHub Pages shows 404.html for any missing address, and the page
sends an old address (ASO-….html, from before the 8 Dec 2026 tidy-up) to the page's new folder.
The map is copied into the page because a 404 page cannot load a script by a relative path.
Run after editing assets/old-paths.js:   python3 src/tools/build_404.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
js = open(os.path.join(ROOT, "assets/old-paths.js"), encoding="utf-8").read()
PRE = '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Page moved · ASO Study Hub</title>\n<style>\nbody{margin:0;background:#fbfbfb;color:#111;font:18px/1.6 "EB Garamond",Georgia,serif}\nmain{max-width:560px;margin:14vh auto;padding:0 24px}\nh1{color:#2b4cff;font-weight:500;font-size:34px;margin:0 0 8px}\n.lab{font:500 11px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#888}\na{color:#2b4cff}\n</style>\n<script>\n'
POST = '\n(function(){\n  // old web addresses (ASO-….html at the top of the site) jump to the page\'s new folder\n  var name = decodeURIComponent(location.pathname.split("/").pop());\n  var seg = location.pathname.split("/")[1];\n  var base = /\\.github\\.io$/.test(location.hostname) && seg ? "/" + seg + "/" : "/";\n  if (OLD_PATHS[name]) location.replace(base + OLD_PATHS[name] + location.search + location.hash);\n  window.HUB = base;\n})();\n</script>\n</head>\n<body>\n<main>\n<p class="lab">404 · not found</p>\n<h1>This page is not here.</h1>\n<p>The study files were sorted into folders on 8 December 2026. Open the <a id="hub" href="/">study hub</a> and find the page by subject.</p>\n</main>\n<script>document.getElementById("hub").href = window.HUB || "/";</script>\n</body>\n</html>\n'
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(PRE + js + POST)
print("wrote 404.html")
