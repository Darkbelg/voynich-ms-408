"""Show the original colour details with links to the current book."""
from prepare import *
import os, tempfile,sys
sources={int(r['order']):r for r in rows(analysis.parent/'index.csv',',')}
plates=[(203,'row19',45,1155,2410,370),(203,'context',30,1800,2250,515),
        (203,'lower',620,2850,920,320),(108,'row4',680,665,650,345),(47,'row9',1020,933,550,289)]
marks=project([47,108,203])
for n,plate,x,y,w,h in plates:
    subprocess.run(['vips','crop',analysis.parent/sources[n]['file'],here/(plate+'.png'),*map(str,[x,y,w,h])],check=True)
html="""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Predicting a sign · MS 408</title>
<link rel="stylesheet" href="../font/forms.css">
<style>
*{box-sizing:border-box}body{max-width:980px;margin:0 auto;background:#eeede5;color:#173c33;padding:12px;font:15px/1.48 system-ui,sans-serif}
main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
article{border:1px solid #d5d5c9;border-radius:10px;padding:12px;background:#fcfbf7}
article:last-child{grid-column:1/-1}
h2{font:normal 21px/1.15 Georgia,serif;margin:0 0 10px}
h2 b{font:600 16px system-ui}
a{color:inherit;text-underline-offset:3px}a:hover{color:#8f390f}
.crop{position:relative;overflow:hidden;border-radius:5px 5px 0 0;display:block}
.crop img{position:absolute;max-width:none}
.key{position:relative;height:57px;background:#e6ede7}
.key a{font-family:"MS 408 Forms",system-ui,sans-serif;position:absolute;top:0;transform:translateX(-50%);text-align:center;min-width:37px;padding:2px 3px 1px;text-decoration:none;font-size:29px;line-height:30px}
.key b{display:block;margin-top:5px;font:600 13px/19px system-ui}
.focus{background:#f7d8b8;color:#753017}
footer{padding:10px 0}footer a{margin-right:12px}
@media(max-width:800px){main{grid-template-columns:1fr}article:last-child{overflow:auto}article:last-child section{min-width:665px}.key a{min-width:26px;font-size:24px}.key b{font-size:11px}}
</style></head>
<body><main>"""
def card(plate,head,runs,box,focus):
    n,_,x,y,w,h=next(r for r in plates if r[1]==plate)
    l,t,W,H=box
    assert x<=l and y<=t and l+W<=x+w and t+H<=y+h
    s=f'<article><h2>{head}</h2><section><a class="crop" style="aspect-ratio:{W}/{H}" href="{plate}.png"><img alt="Original writing, select to see the surrounding passage" src="{plate}.png" style="width:{w*100/W}%;left:{(x-l)*100/W}%;top:{(y-t)*100/H}%"></a><div class="key">'
    for run in runs:
        assert marks[n,run]
        for m in marks[n,run]:
            ink,code,sign=m[2],m[3],m[5]
            a,b=int(m[7]),int(m[9])
            offset=100*((a+b)/2-l)/W
            cls='focus' if int(ink) in focus else ''
            s+=f'<a class="{cls}" style="left:{offset:.2f}%" href="../parallel/index.html#{n}/0/{ink}" title="Ink {ink}">{sign}<b>{code}</b></a>'
    return s+'</div></section></article>'
html+=card('row4','f54v · Both predictions fit',[10800401,10800402],(748,764,255,109),[108004002,108004005])
html+=card('row9','f24r · Same neighbours, two middles',[4700905,4700906],(1174,1019,255,109),[47009017,47009020])
html+=card('row19','f115r · Line 19, two adjacent sequences differing at the third sign',[20301909,20301910],(1745,1319,467,143),[203019050,203019057])
html+='''</main><footer>Select a photograph for the surrounding lines or a sign to see it in the visual book. The gaps between each pair are uncertain.
<p><a href="README.md">Tests and counts</a><a href="reader.md">Agent's observations</a><a href="context.png">Lines 29 and 31</a><a href="lower.png">Line 43</a><a href="../grounding/sources.tsv">Yale sources</a></p></footer></body></html>'''
(here/'index.html').write_text(html)
if '--preview' in sys.argv:
    with tempfile.TemporaryDirectory(dir=analysis.parent) as tmp:
        args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+tmp,'--virtual-time-budget=12000','--window-size=980,746']
        subprocess.run(args+['--screenshot='+str(here/'comparison.png'),(here/'index.html').as_uri()],env=dict(os.environ,TMPDIR=tmp),check=True,timeout=60,capture_output=True)
