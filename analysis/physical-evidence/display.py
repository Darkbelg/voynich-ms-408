from common import *
from html import escape as e
rows=read('comparisons.csv')
faces=list(dict.fromkeys(r['folio'] for r in rows))
names=['Stroke','Gap','Join','Mark','Edge','Overlap','Colour','Field']
classes={'agree':('a','='),'opposite':('o','×'),'resolved':('r','+'),'lost clarity':('u','−'),'both unclear':('b','?'),'no RGB':('n','·')}
chart="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Blinded readings of MS 408</title>
<style>
*{box-sizing:border-box}body{margin:0;color:var(--foreground,#262723);font:14px/1.45 var(--font-sans,system-ui)}
table{width:100%;border-spacing:3px;table-layout:fixed}td,th{height:24px;padding:0;text-align:center;border-radius:4px}th{font-size:12px;font-weight:550}th:first-child{text-align:left;width:60px}td{font:600 16px/1 system-ui}
.a{background:#dcece6;color:#296050}.o{background:#a43c20;color:white}.b{background:#ebdbae;color:#62400b}.r{background:#c9e2f6;color:#184975}.u{background:#e8cfd8;color:#652638}.n{background:#e4e4e4;color:#565656}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;margin:6px 0}.legend b{display:inline-block;width:19px;border-radius:4px;text-align:center;margin-right:4px}
small{font-size:12px}p{margin:5px 0 9px} @media(max-width:515px){th{font-size:11px}thead th:not(:first-child){writing-mode:vertical-rl;transform:rotate(180deg);height:57px;text-align:left}th:first-child{width:45px}}
</style><body><p><strong>Three opposite calls in 69 definite pairs</strong><br>Eight questions per face. Each cell compares the first Yale and Lazarus readings.</p><table><thead><tr><th>Folio</th>"""
chart+=''.join(f'<th>{name}</th>' for name in names)+'</tr></thead><tbody>'
for f in faces:
    chart+='<tr><th>'+f+'</th>'
    for r in [t for t in rows if t['folio']==f]:
        cl,sym=classes[r['primary']]
        chart+=f'<td class="{cl}" title="{r["probe"]} · {r["primary"]} · {e(r["question"])}">{sym}</td>'
    chart+='</tr>'
chart+='</tbody></table><div class="legend">'
for outcome,display in zip(classes,['Agree','Opposite','Clearer in Lazarus','Clearer in Yale','Both unclear','No archive RGB']):
    cl,sym=classes[outcome]
    chart+=f'<span><b class="{cl}">{sym}</b>{sum(t["primary"]==outcome for t in rows)} {display}</span>'
chart+='</div><small>Both readers on each side agreed on the two reversals on f26r. The second Yale reader was unsure about the background on f71r. These are selected details, with no established rate of physical error.</small>'
Path('chart.html').write_text(chart+'</body></html>')
main=chart.replace('<body>','''<body><style>body{max-width:980px;margin:auto;padding:20px}a{color:#165e6a} img{max-width:100%;display:block}details{border-bottom:1px solid #d5dad6;padding:8px 0}summary{cursor:pointer}section{margin:32px 0}h1{font-size:28px}h2{font-size:21px}nav{display:flex;flex-wrap:wrap;gap:14px;padding:12px 0}b.tag{display:inline-block;margin-right:8px;padding:3px 7px;border-radius:4px}figure{margin:12px 0}figcaption{font-size:13px;margin:6px 0}.two{display:grid;grid-template-columns:1fr 1fr;gap:6px}blockquote{margin:6px 0 10px 12px}@media(max-width:640px){.two{grid-template-columns:1fr}body{padding:10px}}</style>
<h1>What changes in a second view of MS 408?</h1>
<p>On f26r, a raised arch looks detached in ordinary light. A fine trail runs down toward the bar in several bands. On the same page a shadow follows a leaf painted on facing f25v. These are different reasons to revisit what the photograph seems to show.</p>''')
main+='<nav>'+''.join(f'<a href="#{f}">{f}</a>' for f in faces)+'</nav>'
main+='<p>Open each question to see all four initial notes. Y means visible, N appears absent or contrary and U uncertain or unavailable. Coordinates refer to the original Yale image. Click an image for full size. See the <a href="README.md">study</a> and <a href="METHODS.md">method</a>.</p>'
credit='Beinecke Rare Book &amp; Manuscript Library MS 408. Multispectral imaging by The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology.'
main+='<small>'+credit+'</small>'
def fig(path,text):return f'<figure><a href="{path}"><img loading="lazy" src="{path}" alt="{text}"></a><figcaption>{text}</figcaption></figure>'
for f in faces:
    group=[r for r in rows if r['folio']==f]
    l=group[0]['probe'][0]
    w=next(t for t in read('windows.csv') if t['id']==l)
    main+=f'<section id="{f}"><h2>{f} · Yale {w["yale"]} · ({w["x"]}, {w["y"]})</h2>'
    main+='<div class="two">'+fig(f'Y/{l}.png','Yale · 900 × 560')+fig(f'M/{l}-001.png','Lazarus · 450 nm')+fig(f'M/{l}-006.png','Lazarus · 625 nm')+fig(f'M/{l}-013.png' if l=='L' else f'M/{l}-007.png','Lazarus · WBUVR25' if l=='L' else 'Lazarus · 365 nm')+'</div>'
    main+=f'<nav><a href="Y/{l}-cards.png">Yale details 1–8</a><a href="M/{l}-cards1.png">Lazarus 1–4</a><a href="M/{l}-cards2.png">Lazarus 5–8</a><a href="follow/{l}.jpg">Additional bands</a>'
    if Path(f'M/{l}-RGB.png').exists():main+=f'<a href="M/{l}-RGB.png">Archive RGB</a>'
    main+='</nav>'
    for r in group:
        cl,sym=classes[r['primary']]
        main+=f'<details><summary><b class="tag {cl}">{r["probe"]} {sym}</b>{e(r["question"])}</summary><p>Yale ({r["X"]}, {r["Y"]}) · {r["primary"]} · {r["replicated"]}</p>'
        for k,title in zip(['y1','y2','m1','m2'],['Yale 1','Yale 2','Lazarus 1','Lazarus 2']):
            main+=f'<blockquote><strong>{title} · {r[k]}</strong> &nbsp; {e(r[k+"_note"])}</blockquote>'
        main+='</details>'
    main+='</section>'
main+='<h2>Physical checks beyond the blind count</h2>'
for path,desc in [('equal-scale.png','f26r and f93r · Yale, 450, 625 and 365 nm at equal scale with local contrast stretched.'),('reverse.jpg','f1r, f8r, f102v1 and f71r · Yale, 940 nm on f1r or transmitted 450 nm elsewhere, mirrored reverse, mirrored opening candidate.'),('opening.png','f116v · Left column shows Yale 116v, 115v and mirrored 116r. Right column shows 116v under reflected 450 and transmitted 450 and 940 nm.'),('aperture-comparison.png','The hole on f116v, then best local matches on f115v, f105v, f104v and f108v. The lower strip emphasizes short strokes.'),('D-page.jpg','f26r · Yale, 365 nm and WBUVR25 above. Below are 940 nm, mirrored 25v and mirrored 26v.'),('lobes.jpg','f47r and pale tip mask, mirrored f46v and f47v, mirrored f45v and f48v. The resemblance on f45v weakens the case for a unique contact.'),('run-of-leaves.jpg','Yale, f43r through f50v, with each verso mirrored. Compare the upper margins across several leaves.')]:
    main+=fig(path,desc)
Path('index.html').write_text(main+'<small>'+credit+'</small></body></html>')
