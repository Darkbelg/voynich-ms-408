"""View original examples and the visual book's three labels."""
from compare import *
import os,subprocess,tempfile
cards={int(r['window']):r for r in rows(out/'windows.tsv')}
sites={r['ink']:r for r in rows(out/'sites.tsv')}
code={'▲':'G87','△':'G7','■':'G3','●':'G296','◆':'G2'}
html=(here/'index.html').read_text().split('</style>')[0].replace('Predicting a sign','G3 and G7 in context')
html=html.replace('href="../font/forms.css"','href="../../font/forms.css"')
html+="""
body{max-width:900px}article{margin-bottom:12px}section{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.crop{aspect-ratio:180/102}.crop img{width:135.55556%;left:-11.11111%;top:-35.29412%}
@media(max-width:620px){section{grid-template-columns:1fr}}
</style></head>
<body>"""
for head,photo,windows in [('f76r · Line 5, the common pairing','76r',[(3,[77,105,126]),(6,[85,109,135])]),
                           ('f13r · Line 5, the reverse pairing in the index','13r',[(2,[87,113,139]),(11,[67,108,148])])]:
    html+=f'<article><h2><a href="{photo}.png">{head}</a></h2><section>'
    for i,centres in windows:
        card=cards[i]
        mark=sites[card['ink']]
        html+=f'<div><a class="crop" href="packet/{i:02}.png"><img src="packet/{i:02}.png" alt="Ink {mark["ink"]} and its neighbours"></a><div class="key">'
        for j,(sign,ink,centre) in enumerate(zip(card['chart'],mark['ids'].split(),centres)):
            cls='focus' if j==1 else ''
            html+=f'<a href="../../parallel/index.html#{mark["scan"]}/0/{ink}" class="{cls}" title="Ink {ink}" style="left:{(centre-20)*100/180:.2f}%">{sign}<b>{code[sign]}</b></a>'
        html+='</div></div>'
    html+='</section></article>'
html+='''<footer>Select a sign to open its ink number or a heading to see the surrounding lines. These are the indexed readings. The faint connection at the far right on f13r is uncertain. <a href="README.md">Results and limitations</a></footer></body></html>'''
(out/'index.html').write_text(html)
if '--preview' in sys.argv:
    with tempfile.TemporaryDirectory(dir=here.parents[1]) as tmp:
        args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+tmp,'--virtual-time-budget=12000','--window-size=850,708']
        subprocess.run(args+['--screenshot='+str(out/'example.png'),(out/'index.html').as_uri()],env=dict(os.environ,TMPDIR=tmp),check=True,timeout=60,capture_output=True)
