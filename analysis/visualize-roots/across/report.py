"""Create the portable, script-free study page from the recorded comparisons."""
from prepare import *
from html import escape as esc
from collections import Counter
import re
pairs={int(x['drawing']):x for x in selected}
src={int(x['order']):x for x in read('../../grounding/sources.tsv')}
inventory={x['id']:x for x in read('../../root-to-page/inventory.csv',',')}
examples={int(x['run']):x for x in read('examples.tsv')}
queries=read('queries.tsv')
closest=read('closest.tsv')
locations=read('locations.tsv')
pages=json.loads(Path('../../parallel/book.js').read_text().split('=',1)[1].strip(';\n '))['pages']
def link(path,caption):
    return f'<a href="{esc(str(path))}">{esc(str(caption))}</a>'
def book(r,ink=None):
    n=int(r['scan'])
    cuts=pages[n-1]['splits']
    half=1+sum(float(r['x'])>k for k in cuts) if cuts else 0
    return f'../../parallel/index.html#{n}/{half}/'+str(ink or r['ink'].split()[0])
def source(n):
    r=src[int(n)]
    return link('../'+r['file'],'TIFF')+' · '+link(r['yale_original_url'],'Yale')
def label(i):
    row=inventory[str(i)]
    return ('' if str(i)[0]=='H' else '#'+str(i)+' · ')+row['folio']
def tile(i):
    return ('earlier/' if str(i).isdigit() and int(i)<68 else '../tiles/')+str(i)+'.jpg'
def figure(pic,title,n=None,small=''):
    return f'<figure><a class="photo" href="{pic}"><img loading="lazy" src="{pic}" alt="{esc(title)}"></a><figcaption>{esc(title)} <span>{source(n) if n else small}</span></figcaption></figure>'
def mini(i,reason):
    return figure(tile(i),label(i)+' · '+reason,inventory[str(i)]['scan'])
def ink(rid,title,indices=()):
    r=examples[rid]
    group=r['seq'].split()
    ids=r['ink'].split()
    assert len(group)==len(ids)==len(r['signs'])
    line=''
    for j,(g,s,k) in enumerate(zip(group,r['signs'],ids)):
        mark=' class="on"' if j in indices else ''
        line+=f'<a{mark} href="{book(r,k)}" title="Ink {k}"><b>{s}</b>{g}</a>'
    gaps=' · possible gap' if r['firm']=='0' else ''
    return f'''<div class="ink"><h4>{esc(title)}</h4><a class="sample" href="{book(r)}"><img loading="lazy" src="details/ink-{rid}.jpg" alt="{r['seq']}"></a>
    <div class="signs">{line}</div><div class="info">{link(book(r),r['panel']+' · '+ids[0]+'–'+ids[-1][-3:])}{gaps} · {source(r['scan'])}</div></div>'''
def sets(*items,cls='two'):
    return f'<div class="{cls}">'+''.join(items)+'</div>'
def list_hits(i,kind='primary'):
    rows=[r for r in locations if r['drawing']==str(i) and r['test']==kind and r['source']=='0']
    if not rows:return ''
    return f'<details><summary>Inspect all {len(rows)} other occurrences in the visual book</summary><div class="list">'+''.join(link(book(r),f"{r['panel']} · {r['ink'].split()[0]}"+(' *' if r['firm']=='0' else '')) for r in rows)+'</div><small>* The book allows a different gap on at least one side.</small></details>'
def head(txt):return '<h3>'+txt+'</h3>'
notes={
203:('Strong across parts','The pale stalks enter two hanging scalloped leaves. Below a dotted collar, the second and fourth of five main root branches have little inward spurs. Both readers picked this pair independently. The larger plant has more rows above the discs.','The stem interrupts line 23. The writing resumes to its right on the same baseline. None of the five readable runs on this line occurs on f37v.','d','c',20,'Similar hanging blades, different base'),
206:('Strong across parts','Follow the brown shoulder down to the stepped tips, fine threads and long sweep to the left. The flared blue head and a little green star recur. The leftmost leaf may belong to a neighbour. Both searches picked this pair.','The short strokes inside the curve look like hatching. Three of eight readable runs in the paragraph line below occur on f32v. Seventeen other large-plant scans do at least as well.','b','b',238,'Rounded tips in a fan'),
212:('Strong root','Both searches select this pair. The long curved spur, three straighter projections, then three bent ones above the bar make this more specific than the long shape alone. The thin end turns back underneath. The lower hooks vary.','The caption is faint. The third shape may be a ring, the second a trace and the penultimate bowl open. The two shorter coincidences below rely on different parts of the line.','c','b',91,'A similar return above the body'),
240:('Strong across parts','A flared neck, hooked outer arms and crossed middle strands recur together. On the right, one comb-like leaf echoes the larger plant. Readers starting from either end chose the pair.','The book splits the eight marks at a gap. Both readers favour one inscription here. The other plausible location is just to its left. No complete reading repeats on f19r.','c','a',6,'Crossing shifted to the left'),
117:('Strong leaf','The nearly rectangular leaf bases, fine teeth and paired curved attachments recur. Both searches agree on this detail. The big plant has several axes and a heavy bent root. The small sprig ends in a tuft.','The short inscription fits above the upper left leaf. It also appears in the final pages. The longest shared stretch on f90v1 is three groups.','d','c',182,'More numerous, narrower blades'),
80:('Plausible root','An opening above a single crossing leads into two legs. The tips turn inward here and outward on f51r. Both searches picked the pair. The same crossing occurs with extra arms elsewhere.','The inscription lies between two stalks. The opening ring and following pocket are faint. One extra short slant is possible. Only pairs of adjacent groups recur on f51r.','a','b',87,'Same crossing, three tips'),
87:('Partial root','The reddish crossover in the left plant on f87v looks promising. One arm leaves higher up and a neighbouring root cuts across it. A reader starting at f87v preferred #40, which also resembles #87 when reflected.','The writing fits under the hooked stem. The run on the right might also belong here. Neither sequence occurs on the full scan of f87v.','a','a',40,'Reflected three-tip alternative'),
94:('Weak for the saved root','The long bar suggested f18v. Its alternating diagonal stripes and lack of two ranks of hooklets distinguish it from #212. The drooping branches on f96v repeat the arrow-shaped leaves followed by rows of round fruit-like forms.','The isolated inscription sits above the bend. Its first three groups appear six times on f18v and on 97 of 126 large-plant scans. The full caption differs from the one beside #212.','b','b','H134','Check foliage and hanging clusters'),
191:('Weak for the whole plant','Three layers of scalloped blades suggest f22v. A short fork below them differs from the spiny curved base there. Neither search identified a convincing match across the plant.','The label is near three drawings. Its four-group ending does occur on f22v. Four of the 126 scans contain that ending, and 26 match some four consecutive groups from this caption.','d','c',129,'Scallops with dotted arcs'),
152:('Head only','The dotted centre and rounded blue lobes suggest the heads on f23r. The small head has more lobes and faces sideways. The reader preferred f53r on enlargement. The reverse search picked #213 for the base of f23r.','There is no isolated inscription. The nearest apparent run belongs to line 10. Four of 19 readable runs recur on f23r, and 43 other scans equal or exceed that count.','e','a','H106','Upright oval with short dashes'),
234:('Weak root','The red bands narrow together to a long taper. On f93r the red strands spread apart. A stain hides the upper plant on the small page. The two searches led to different alternatives.','Two readers favour the six marks left of the stalk. The first ring has a fine tail. See the adjoining inscription and other occurrences below.','e','a','H048','Closer curve and taper')}
def row(i):
    r=pairs[i];h=r['plant']; part=r['part']; n=r['scan'];t=r['target']
    grade,why,caption,a,b,alt,reason=notes[i]
    url=f'../index.html#{i}/{h}/features/{part}'
    name=label(i)+' → '+label(h)+(' left' if i==87 else '')
    out=f'<article id="d{i}"><div class="eyebrow">{grade} · saved {part}</div><h2>{name}</h2>'
    out+=sets(figure(f'details/small-{i}.jpg',label(i),n),figure(f'details/large-{i}.jpg',label(h)+' · detail',t),figure(tile(h),label(h)+' · plant',t),cls='three')
    out+=f'<p>{why}</p><div class="links">{link(url,"Open circled comparison")} · {link("records/visual-"+a+".md","From the small drawing")} · {link("records/reverse-"+b+".md","From the large plant")}</div>'
    inklink=link('records/ink'+{178:'177',182:'182a'}.get(n,str(n))+'.md','Read the ink notes')
    if n==182:inklink+=' · '+link('records/ink182b.md','Second reading')
    context={212:('stems','Wider view of #212'),240:('lower','Whole lower row')}.get(i)
    if context:inklink+=' · '+link('details/'+context[0]+'.jpg',context[1])
    out+=f'<p>{caption} {inklink}</p>'
    if i==240:
        out+=sets(ink(18210701,'By the neck · first part',[4]),ink(18210702,'Continuation?',[0,1,2]),ink(3701102,'f19r · near the end of line 11',[2,3,4,5]),cls='three')
        out+='<p>The last four shapes recur together on f19r and nine other large-plant scans. The short right part occurs on its own in 48 other places. The full eight do not recur as one indexed run.</p>'+list_hits(i,'right')
    elif i in [152,203,206]:
        out+='<div class="note">No separate caption · '+link("prose.tsv","See the nearby line and its matches")+'</div>'
        overlaps=[r for r in read('prose.tsv') if int(r['drawing'])==i and r['hit']]
        if overlaps:
            out+='<details><summary>Compare the repeated writing on the nearby line</summary><p>These are portions of a longer line. Each pair shows the first occurrence on the target page. The count beneath it includes every large-plant scan with those groups.</p>'
            for hit in overlaps:
                out+=sets(ink(int(hit['run']),'In the nearby paragraph'),ink(int(hit['hit'].split()[0]),'On '+label(h)))
                out+='<small>Found on '+hit['scans']+' of 126 large-plant scans.</small>'
            out+='</details>'
    elif i!=234:
        w=v['ink'][str(i)]['runs'][0]['id']
        q=next(z for z in queries if z['drawing']==str(i) and z['test']=='primary')
        details={212:(3600804,'f18v · line 8',range(4,8),range(4)),191:(4401904,'f22v · line 19',range(2,6),range(2,6)),94:(71,'f18v · first run',range(3),range(3)),117:(3402302,'Same groups on f17v',[],[]),87:(2600403,'Same groups on f13v',[],[])}
        if i in details:
            k,title,left,right=details[i]
            out+=sets(ink(w,'Beside #'+str(i),left),ink(k,title,right))
        else:out+=ink(w,'Beside #'+str(i))
        out+=f'''<div class="note">Full caption on {label(h)} <strong>0</strong> · Elsewhere <strong>{q['other']}</strong> · With firmer spacing there <strong>{q['firm']}</strong></div>'''+list_hits(i)
    if i==212:
        out+='<p>The four highlighted groups occur on five large-plant scans. The next group on f18v is G63. Three other scans continue with G64, as #212 does. Their outer gaps are less secure. Allowing any four adjacent groups from #212 gives 22 scans. The drawing is more convincing than the writing.</p>'
        out+=sets(*(ink(k,lab,range(5)) for k,lab in [(2800408,'f14v'),(3500102,'f18r'),(8601505,'f43v')]),cls='three')
        out+='<details><summary>Another possible match at the start of f18v</summary><p>Ignoring the tiny trace after the first pair of shafts and taking the next pocket as a ring gives G3 G87 G54 G64. That matches the opening of f18v. The same four shapes occur on 23 large-plant scans. The alternative still leaves the remainder unexplained.</p>'+sets(ink(w,'#212 · disputed beginning'),ink(71,'f18v · first run'))+'</details>'
    if i==94:out+='<p>'+link('../f99r-96v/index.html','See the separate test against f96v')+' · '+link('#d212','Compare #212 at f18v')+'</p>'
    if i==234:out+=sunflower()
    if i!=234:out+='<details><summary>Another comparison · '+label(alt)+'</summary>'+sets(mini(i,'Saved drawing'),mini(alt,reason))+'</details>'
    return out+'<div class="end">'+link('#overview','↑ All comparisons')+'</div></article>'
def sunflower():
    out='''<section id="sunflower"><h3>Can we read “sunflower” or “sunflower root”?</h3>
    <p><strong>No secure reading for either.</strong> The saved root comparison is <a href="#d234">#234 with f93r</a>. Our <a href="../plant-names.tsv">name list</a> puts sunflower fourth on both f93r and f28v. These are separate visual suggestions. The head on f93r forms a pointed, speckled mound. The large disc on f28v has long twisting rays and an open centre.</p>'''
    out+=sets(mini('H125','Saved comparison'),mini('H054','Other sunflower proposal'),mini(124,'Reverse choice for f93r'),cls='three')
    out+='''<p>The reader starting from f93r chose #124 for its arching leaves and spreading reddish strands. It lacks the head. Its possible inscription also fails to recur on f93r. Starting with #234 led instead to f26r for the taper alone.</p>'''
    out+='<details><summary>Inspect the competing root and the writing near #124</summary>'+sets(mini('H048','Strands narrow together, then cross'),ink(17711201,'#124 · uncertain placement'))+'</details>'
    out+=head('Read the marks beside the stalk')
    out+=sets(figure('details/band.jpg','f102v1 · jar, three roots and the paragraph',182),
        '<div>'+ink(18210101,'#234 · fine line below the first ring',range(5))+ink(18210201,'Next inscription · no clear tail',range(5))+ink(18200301,'Third line below · no opening ring',range(4))+'</div>',cls='context')
    out+='''<p>The first inscription almost touches the pale stalk. A fine line falls to the left from the opening ring to pixel (639, 777). The neighbouring inscription lies between a pointed fan and an orange swelling. It has a plain opening ring. The visual book groups these two forms together. A stain obscures the joins above the roots, so the exact ownership of the writing remains open.</p>'''
    out+=head('A promising start on f93r, then a different ending')
    out+=sets(ink(18210101,'#234 · above the red bands',range(5)),ink(16700207,'f93r · second line, right end',range(5)))
    out+='''<p>The shapes agree through the double loop G64. Beside #234 a single descending curl G75 follows. On f93r the sequence continues with G57 G54 G63. The five shared groups occur together on 18 of 126 large-plant scans. Allow any five consecutive groups from the inscription and that rises to 29 scans.</p>
    <p>The six-group reading has <strong>77 other whole occurrences</strong> in the visual book, including 17 in zodiac scans and 16 in other sky scans. Forty of the 77 have firmer gaps on both sides. These counts compare the book’s groups. They leave the fine tail unresolved.</p>'''
    out+=sets(ink(9500503,'Other plant · f48r'),ink(12100202,'Sky · f67r1'),ink(12701502,'Zodiac · f70v2'),ink(18503007,'Final section · f104r'))
    out+=list_hits(234)
    out+='''<p>Counting the tail as G54 instead gives just four other occurrences, all in the final section. Treating the small cup G296 as part of the preceding foot, with or without that tail change, gives 26 or zero. Removing the opening ring gives 27. None of those complete alternatives appears on f93r or f28v. The nine complete group sequences the two large pages share each occur at least 59 times in the book.</p>
    <p>These observations leave room for a different ending or for a word that serves several purposes. They give no way to choose the meaning “sunflower.” A more useful test would predict the same distinctive part of a name in a newly matched picture while excluding visually different plants.</p>
    <div class="links"><a href="queries.tsv">All readings</a> · <a href="shared-pages.tsv">f93r and f28v</a> · <a href="details/f93r.jpg">Line context on f93r</a> · <a href="records/ink182a.md">Reader A</a> · <a href="records/ink182b.md">Reader B</a></div></section>'''
    return out
def table():
    out=''
    for i,rec in notes.items():
        h=pairs[i]['plant']
        cap=v['ink'][str(i)]
        signs=' '.join(''.join(z[0] for z in r['signs']) for r in cap['runs'])
        state={'clear':'No full repeat','none':'No isolated caption','uncertain':'Gap uncertain'}[cap['place']]
        out+=f'''<a href="#d{i}" class="row"><span class="tiles"><img alt="" src="{tile(i)}"><img alt="" src="details/large-{i}.jpg"></span><span><b>#{i} → {label(h)}</b><small>{rec[0]}</small></span><span><b class="glyphs">{signs}</b><small>{state}</small></span></a>'''
    return out
def audit():
    return '''<section class="study" id="root"><div class="eyebrow">Testing a part name</div><h2>Does the little ring mean “root”?</h2>
    <p>Of the seven single likely captions, five come from saved root comparisons. Only <strong>▲ G87</strong> occurs in all five. Both other captions contain it too. We extended the check to all 67 clearly placed, readable single captions in the gallery, using the main feature assigned before this study.</p>
    <div class="counts"><div><b>27 / 31</b> root drawings with ▲</div><div><b>31 / 36</b> leaf drawings with ▲</div></div>
    <p>That is 87% versus 86%. This ring alone gives us no way to distinguish the two sets. The categories describe the main visible feature. A drawing can include both leaves and a root. <a href="controls.tsv">Inspect the 67 cases</a></p></section>'''
def index():
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eleven drawings across the manuscript · Visualize Roots</title><link rel="stylesheet" href="study.css"></head><body>
<header><nav><a class="brand" href="../index.html#saved">‹ Visualize Roots</a><a href="#overview">All 11</a><a href="#sunflower">Sunflower</a><a href="#root">Root</a><a href="#evidence">Records</a></nav></header>
<main><div class="intro"><div class="eyebrow">Beinecke MS 408 · 20 December 2026 · Fixed study</div>
<h1>Do the captions follow the plants?</h1>
<p>Four of your eleven comparisons stand out in both directions. The readers picked the same drawing from the large plants and again from the small ones. None of the seven likely single captions recurs in full on its proposed large page.</p>
<div class="links"><a href="#sunflower">The sunflower question ↓</a> · <a href="#root">Test a sign for root ↓</a> · <a href="../index.html#saved">Live saved list ↗</a></div></div>
<section id="overview"><h2>From the closest visual matches to the weakest</h2><p>Choose a pair for the photographs, ink and alternatives. The signs beneath each ink sample open the corresponding marks in the visual book. Green highlights show the groups under comparison.</p>
<div class="rows">'''+table()+'''</div></section>'''+audit()+''.join(row(i) for i in notes)+'''
<section class="study" id="evidence"><h2>What was tested</h2>
<p>These are the first 11 bookmarks, all saved as “Keep for review”. Later edits in the gallery leave this record unchanged. Five readers compared small drawings against 238 small and 134 large views. Three more started from the ten distinct large targets. Separate readers inspected the writing. They shared the same photographs and illustrated sign guide. Selection by the gallery may favour an existing visual resemblance.</p>
<p>The search used 37,314 readable runs on scans 3–205 with the visual book’s current group boundaries. A run is a stretch of writing the book separates from its neighbours. It need not be a word. We counted complete sequences and looked for shorter stretches on every large-plant scan. Exclusions, alternative readings, spacing and exact coordinates are recorded below. A missing match cannot exclude a different word form or lost ink.</p>
<div class="links"><a href="README.md">Methods and limits</a> · <a href="originals/root-comparisons.tsv">The export</a> · <a href="pairs.tsv">Selected parts</a> · <a href="crops.tsv">Photograph coordinates</a> · <a href="../../grounding/sources.tsv">Yale register</a> · <a href="../../dictionary/10-review/visual/reader-guide/index.html">Sign guide</a></div>
<div class="links"><a href="queries.tsv">Readings</a> · <a href="locations.tsv">All occurrences</a> · <a href="closest.tsv">Closest passages</a> · <a href="fragments.tsv">Shared groups</a> · <a href="ranks.tsv">Other scans</a> · <a href="prose.tsv">Nearby lines</a> · <a href="checks.sha256">Checksums</a></div>
<p><a href="#overview">↑ Back to the comparisons</a></p></section></main></body></html>'''
Path('index.html').write_text(index()+'\n')

