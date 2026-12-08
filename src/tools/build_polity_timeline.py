#!/usr/bin/env python3
"""Builds ga/guides/polity-timeline.html from ga/guides/viceroys-timeline.html (same layout) + src/guide/polity-timeline-data.js"""
import re,sys
src=open('ga/guides/viceroys-timeline.html').read()
data=open('src/guide/polity-timeline-data.js').read()
def sub(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:60],src.count(a)); src=src.replace(a,b)
# data script
i=src.index('<script>\n/* ====')
j=src.index('</script>',i)
src=src[:i]+'<script>\n'+data+'\n'+src[j:]
sub('<title>Governors-General & Viceroys of British India · 1773–1950</title>','<title>Indian Polity Timeline · 1773–today</title>')
sub('--c-o:#c03a7d;','--c-o:#c03a7d; --c-m:#0e9384; --c-j:#d6453d;')
sub('OPSC ASO · General Studies · Modern India','OPSC ASO · General Studies · Polity')
sub('<h1>Governors-General &amp; Viceroys <span>1773–1950</span></h1>','<h1>How the Constitution grew <span>1773–today</span></h1>')
sub('Every man who ruled British India, in order. What each one brought in (Acts, reforms, commissions), the wars he fought, and what happened in the country while he was in charge, including Odisha.','Every Act, Amendment, committee and court case that built Indian polity, in the order it happened. From the Regulating Act of 1773, through the Constituent Assembly, to the latest Amendments, with the Odisha links on the way.')
sub('whose years you are reading','which years you are reading')
sub('<h2>175 years at true scale</h2><p>Bar width = years in office</p>','<h2>250 years at true scale</h2><p>Bar width = years in the period</p>')
sub('<h2>Easy to mix up</h2>','<h2>Easy to mix up</h2>')
sub('The pairs examiners use for wrong options.','The pairs examiners use for wrong options.')
sub('<h2>Who was it?</h2>','<h2>When was it?</h2>')
sub('The exam usually asks it this way round: an Act, war or event, and whose time it was.','The exam usually gives an Act, Amendment, case or committee and asks the year, the person or what it did.')
sub('Ilbert Bill, Sati, Durand Line…','Kesavananda, 42nd, Cabinet Mission…')
sub('Facts are from standard textbooks; there is no official answer key. Lines marked <span class="chk" style="margin:0">CHECK</span> need a second source. Years in office are rounded to the month. Made 29 Nov 2026 for OPSC ASO 2027.','Facts are from standard textbooks and our Polity Guide; there is no official answer key. Lines marked <span class="chk" style="margin:0">CHECK</span> need a second source (the 2025–26 news lines most of all). Made 1 Dec 2026 for OPSC ASO 2027.')
# JS
sub('var Y0=1772, Y1=1950.2;','var Y0=1772, Y1=2027.2;')
sub('var bands=[["bengal",1773,"GG of Bengal","Bengal"],["india",1833,"GG of India","India"],["vic",1858,"Viceroys","Viceroys"],["dom",1947,"",""]];','var bands=[["co",1773,"Company rule","Company"],["crown",1858,"Crown rule","Crown"],["mk",1946,"",""],["rep",1950,"The Republic","Republic"]];')
sub('r.era==="vic"||r.era==="dom"','r.era==="mk"||r.era==="rep"',2)
sub('[1775,1800,1825,1850,1875,1900,1925,1947]','[1800,1850,1900,1950,2000,2025]')
sub('[1800,1850,1900].forEach','[1800,1850,1900,1950,2000].forEach')
sub('[[RULERS.length,"rulers"],[nItems,"Acts, reforms and events"],[nAct,"Acts"],[nCom,"commissions"],[nOd,"Odisha links"],[nPyq,"asked in past papers"]]','[[RULERS.length,"periods"],[nItems,"dated entries"],[nAct,"Acts"],[nAm,"Amendments"],[nJ,"court cases"],[nCom,"committees"],[nOd,"Odisha links"],[nPyq,"asked in past papers"]]')
sub('var nItems=0,nPyq=0,nOd=0,nAct=0,nCom=0;','var nItems=0,nPyq=0,nOd=0,nAct=0,nCom=0,nAm=0,nJ=0;')
sub('if(i[1]==="c")nCom++','if(i[1]==="c")nCom++;if(i[1]==="m")nAm++;if(i[1]==="j")nJ++')
sub('w:r.n,y:String(i[0])','w:r.s,y:String(i[0])')
sub('esc(e.w.replace(/^Lord /,""))','esc(e.w)')
sub('The Company takes Bengal','The Company’s charters',2)
sub('Before 1773','Before 1773',2) if False else None
src=src.replace('<div class="lab">Rulers</div>','<div class="lab">Periods</div>')
open('ga/guides/polity-timeline.html','w').write(src)
print(len(src))
