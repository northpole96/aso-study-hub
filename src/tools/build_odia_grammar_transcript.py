#!/usr/bin/env python3
"""Builds odia/guides/class9-grammar-transcript.html (and src/pyq/...-layout.txt) from the BSE Odisha
Class 9 grammar PDF. Pipeline: python3 src/tools/odia_grammar_decode/layout.py (needs pypdf, run in a venv)
 -> runs.json, then faithful.py -> txt. Run this script from the folder that holds runs.json + the decode files."""
import sys, json, html
sys.path.insert(0, '.')
import faithful
CH=[("ପ୍ରଥମ","ଶବ୍ଦଗଠନ",7),("ଦ୍ୱିତୀୟ","ସନ୍ଧି",17),("ତୃତୀୟ","ସମାସ",32),("ଚତୁର୍ଥ","ଉପସର୍ଗ",46),("ପଞ୍ଚମ","କୃଦନ୍ତ",58),
    ("ଷଷ୍ଠ","ତଦ୍ଧିତ",66),("ସପ୍ତମ","କାରକ ଓ ବିଭକ୍ତି",81),("ଅଷ୍ଟମ","ଅନୁଚ୍ଛେଦ ଲିଖନ",99),("ନବମ","ବିଜ୍ଞାପନ ଲିଖନ",106),("ଦଶମ","ସରକାରୀ ପତ୍ର ଓ ଦରଖାସ୍ତ",111)]
pages=[faithful.render(faithful.page_lines(rs)) for rs in faithful.runs]
toc=''.join(f'<li><a href="#p{p}"><span class="t">{html.escape(a)} · {html.escape(b)}</span><span class="d"></span><span class="n">PDF p.{p}</span></a></li>' for a,b,p in CH)
body=''.join(f'<section class="pg" id="p{i}"><div class="lab">PDF PAGE {i} / 120</div><pre>{html.escape(chr(10).join(l))}</pre></section>' for i,l in enumerate(pages,1))
T=open('transcript_template.html',encoding='utf-8').read()
open('/Users/v8/Desktop/ASO/odia/guides/class9-grammar-transcript.html','w',encoding='utf-8').write(T.replace('@@TOC@@',toc).replace('@@BODY@@',body))
print('ok',len(pages))
