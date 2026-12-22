"""Write a small local gallery of the exact inscription and the G3 counterexamples."""
from corpus import *
from html import escape
import tempfile
folder=Path('comparison')
folder.mkdir(exist_ok=True)
src=sources()
def gallery(cards):
    # Keep the same relative links when opening the cards outside the report.
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><base href="../">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Five signs near roots · MS 408</title>
<link rel="stylesheet" href="../blocks/style.css"><link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="findings.css"></head>
<body><header><a href="findings.html#roots">Five signs near roots</a></header>
<main class="grid">""" + cards + '</main></body></html>'

def clips():
    runs,lines=corpus()
    book={m['ink']+'.'+str(m['part']):m for m in source('live')}
    records=[];cards=[]
    def add(n,i,ink,title):
        ms=runs[n,i] if n==162 else lines[n,i]
        a=next(j for j,m in enumerate(ms) if m.id==str(ink))
        ms=ms[a:a+(5 if n==162 else 7 if ink==199014024 else 6)]
        r=src[n]
        rectangles=[book[m.id+'.'+str(m.part)] for m in ms]
        cx=round((min(m.l for m in ms)+max(m.r for m in ms))/2)
        cy=round((min(m.y for m in ms)+max(m['bottom'] for m in rectangles))/2)
        x=cx-130;y=cy-78
        out=folder/f'{ink}.png'
        with tempfile.TemporaryDirectory() as tmp:
            t=tmp+'/area.tif'
            subprocess.run(['vips','crop',r['file'],t,str(x),str(y),'260','156'],check=True)
            subprocess.run(['vips','resize',t,out,'2','--kernel','linear'],check=True)
        records.append(dict(scan=n,folio=r['yale_label'],row_or_run=i,ink=ink,source=r['file'],yale=r['yale_original_url'],
            x=x,y=y,w=260,h=156,guide=shown(codes(ms)),numbers=' '.join(m.ref for m in ms)))
        links=''.join(f'<a href="../parallel/index.html?lines#{n}/0/{m.id}/{m.part}" title="Ink {m.ref}">{symbols.get(m.c,m.c)}<small>{m.c}</small></a>' for m in ms)
        caption='Isolated run' if n==162 else 'Line '+str(i)
        folio='88v–89r' if n==162 else r['yale_label']
        cards.append(f"""<article><h2>{folio} · {caption.lower()}</h2><span class="note">{title}</span>
        <a href="{out}"><img width="520" height="312" src="{out}" alt="Colour photograph, scan {n} at {x}, {y}"></a>
        <div class="symbols">{links}</div>
        <div class="links"><a href="../parallel/index.html?lines#{n}/0/{ink}/1">Ink {ink}</a><a href="{r['file']}">Local TIFF</a><a href="{r['yale_original_url']}">Yale</a></div></article>""")
    add(162,16231001,162310001,'Inscription near two roots')
    add(184,27,184027001,'Earlier starred opening')
    add(199,10,199010001,'Later starred opening')
    add(199,14,199014024,'Near match · three free tips')
    add(199,27,199027028,'Inside a line after ■')
    add(199,29,199029018,'Inside a line after ■')
    add(184,23,184023001,'At a line start after ✚')
    add(199,42,199042001,'A different ending after △')
    add(201,32,201032001,'Matching ending after ■')
    save('results/comparisons.tsv',records)
    Path('comparison/cards.html').write_text(gallery('\n'.join(cards)))
    print([(d['ink'],d['guide']) for d in records])
if __name__=='__main__':clips()
