"""Static illustrated report. The live save queue is never read or changed here."""
from compare import *
from html import escape as esc
from PIL import Image
notes={int(r['id']):r for r in read('observations.tsv')}
ranks={(int(r['drawing']),r['test']):r for r in read('rank.tsv')}
shared=read('common.tsv')
tests=read('captions.tsv')
readings=js('../../parallel/book.js')['pages']
photos={Path(r['crop']).stem:r for r in read('crops.tsv')}
def table(name):
    lines=Path('readers/'+name+'.md').read_text().splitlines()
    return {int(t[1]):[v.strip() for v in t[4:6]] for t in (l.split('|') for l in lines if re.match(r'^\| \d+ ',l))}
heads,cups=table('heads'),table('cups')
def link(path,caption):
    return f'<a href="{esc(str(path))}">{esc(str(caption))}</a>'
def booklink(w):
    cuts=readings[w.n-1]['splits']
    half=1+sum(w.x>k for k in cuts) if cuts else 0
    return f'../../parallel/index.html#{w.n}/{half}/'+w.items[0][2]
def place(w):
    return link(booklink(w),str(panel(w))+' · '+w.items[0][2])
def src(n):
    r=sources[n]
    return link('../'+r['file'],'TIFF')+' · '+link(r['yale_original_url'],'Yale')
def lines(ws):
    return '<div class="sign">'+' &nbsp; '.join(symbols(w) for w in ws)+'</div><div class="code">'+' &nbsp; / &nbsp; '.join(groups(w) for w in ws)+'</div>'
def ink(k,title='',extra=''):
    r=photos[str(k)]
    ws=[runs[int(w)] for w in r['runs'].split()]
    w=ws[0]
    info=f'<div class="ref">{place(w)} · {src(w.n)}</div>'
    with Image.open(r['crop']) as im: width,height=im.size
    return f"""<figure class="ink"><figcaption>{title}</figcaption><a class="detail" href="{r['crop']}"><img loading="lazy" src="{r['crop']}" alt="{' / '.join(groups(x) for x in ws)}" width="{width}" height="{height}"></a>{lines(ws)}{info}{extra}</figure>"""
def grid(*items,cn='two'):return '<div class="'+cn+'">'+''.join(items)+'</div>'
def tile(k,title,b=None,href=None):
    k=str(k)
    e=atlas['entries'][k]
    dest=href or '../tiles/'+k+'.jpg'
    ring=''
    if b:
        x,y,a,z=b
        ring=f'<i style="left:{x}%;top:{y}%;width:{a-x}%;height:{z-y}%"></i>'
    w,h=Image.open('../tiles/'+k+'.jpg').size
    return f"""<figure class="plant"><a href="{dest}"><span style="--ratio:{w/h:.7f};aspect-ratio:{w}/{h}"><img loading="lazy" src="../tiles/{k}.jpg" width="{w}" height="{h}" alt="{esc(title)}">{ring}</span></a><figcaption>{title}</figcaption><small>{src(e['n'])}</small></figure>"""
def article(i):
    t=pairs[i];k=str(i);h=t['h'];n=t['n'];p=t['part'];d=notes[i]
    path='../index.html#'+t['path']
    item=next(x for x in top[k][p]['items'] if x['id']==h)
    f=atlas['entries'][k]['folio']
    pictures=grid(tile(k,'#'+k+' · '+f,href=path),tile(h,t['folio']+' · '+p,item['box'],path),cn='duo')
    q=[r for r in tests if int(r['id'])==i and r['test']==label(i)]
    marks=ink('d'+k,'Proposed caption') if captions[i] else '<div class="empty">No separate caption</div>'
    if full(i):
        u=q[0]
        if u['whole']:
            marks+='<p>Whole run with doubtful spacing · '+' · '.join(place(runs[int(v)]) for v in u['whole'].split())+'</p>'
        else:marks+=f'<p>No whole hit on {t["folio"]}. Elsewhere among the 129 botanical panels, {u["exact_panels"]} contain this whole run.</p>'
    if i==204:marks+='<p>Excluded edge · '+place(runs[18011501])+' · '+link('../nightshade/README.md','Overlap check')+'</p>'
    fr=ranks[i,'firm']; lr=ranks[i,'loose']
    def rank(r,pre=''):
        a=r[pre+'first'];b=r[pre+'last']
        return a if a==b else a+'–'+b
    block=adjacent(i)
    peers=[a for a in pairs if a!=i and (pairs[a]['n'],blocks[a][0])==(n,blocks[i][0])]
    names='Also used for '+', '.join(link('#d'+str(a),'#'+str(a)) for a in peers)+'.' if peers else ''
    body=f'<p>{link(booklink(block[0]),"Scan "+str(n)+" · segments "+fr["lines"])}. {names}</p>'
    body+='<table><thead><tr><th>Spacing</th><th>Shared</th><th>Of 129</th><th>Of 5</th></tr></thead><tbody>'
    for title,r in [('Firm',fr),('Allow doubtful',lr)]:
        body+=f'<tr><td>{title}</td><td>{r["common"]}</td><td>{rank(r)}</td><td>{rank(r,"five_")}</td></tr>'
    body+='</tbody></table>'
    common=[x for x in shared if int(x['drawing'])==i and x['test']=='loose']
    sure={x['seq'] for x in shared if int(x['drawing'])==i and x['test']=='firm'}
    if common:
        body+=f'<details><summary>Inspect {len(common)} shared forms</summary><p>Least frequent first. Counts include uncertain spaces. A dot marks a form also shared with firm spaces.</p>'
        for x in common:
            def occ(field):return ' · '.join(place(runs[int(a)]) for a in x[field].split())
            body+=f'<div class="hit"><b>{x["symbol"]} {"•" if x["seq"] in sure else ""}</b> {x["seq"]} · {x["panels"]} panels<br>{occ("from_runs")} → {occ("to_runs")}</div>'
        body+='</details>'
    l=d['forward']
    old='../last-pairs/index.html' if l=='6' else '../across/index.html#d'+k
    rd=(link(old,'Earlier image checks') if l in ['0','6'] else link('readers/forward'+l+'.md','Small first')+' · '+link('readers/reverse'+d['reverse']+'.md','Large first'))
    note=('../nightshade/README.md' if i in (203,204) else '../across/records/ink175.md' if i in (80,87,94) else 'readers/ink'+str(179 if i in (191,192) else 181 if n==182 else n)+'.md')
    otherid=[a for a in pairs if a!=i and target(a)==target(i)]
    also=link('#d'+str(otherid[0]),'Also chosen for #'+str(otherid[0])) if otherid else ''
    return f"""<article id="d{i}"><header><h3>{link(path,'#'+k+' · '+f+' → '+t['folio'])}</h3><span>{esc(label(i))}</span>{also}</header><div class="record"><div>{pictures}<p>{d['comparison']}</p><small>{rd}</small></div><div>{marks}<p>{d['reading']}</p><small>{link(note,'Placement notes')}</small></div><div><h4>Nearby writing</h4>{body}</div></div></article>"""

def echo_gallery():
    views=[]
    for r in read('echoes.tsv'):
        j=int(r['id'])
        tag=f'#{j} · {r["page"]}'
        note=f'<p>Left eye · {" / ".join(heads[j])}<br>Low cups · {" / ".join(cups[j])}</p>'
        views.append(ink('control'+str(j),tag,note))
    return grid(*views,cn='three')
def report():
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>The writing beside 28 plants · Visualize Roots</title><link rel="stylesheet" href="report.css">
<body id="top"><nav><a href="../index.html#saved">← Saved comparisons</a><a href="#roots">#212</a><a href="#captions">Captions</a><a href="#paired">Repeated plants</a><a href="#paragraphs">Paragraphs</a><a href="#all">All 28</a><a href="README.md">Methods</a></nav>
<main><header class="intro"><small>VISUALIZE ROOTS &nbsp; / &nbsp; MS 408 &nbsp; / &nbsp; 20 DEC 2026</small><h1>Can the writing find the plant?</h1>
<p>Twenty-eight drawings point to 24 large plants. The best lead is a repeated passage near <a href="#roots">the hooked root on f102r2</a>. A second page with a different root challenges the reading. No plant name or word for a plant part passes the test.</p></header>
<div class="three stats"><a href="#captions"><strong>0 of 12</strong>complete captions recur with firm gaps</a><a href="#paired"><strong>4</strong>large plants chosen twice</a><a href="#paragraphs"><strong>27</strong>firm shared forms across the 28 comparisons, against 35.5 expected after shuffling</a></div>
<section id="roots"><div class="kicker">01 &nbsp; / &nbsp; The strongest lead</div><h2>One hooked root, two repeated passages</h2>
<p>Follow the swollen upright down to the bar, then count the short fingers above it. At the far right, a strand curls back under the root. The combination is persuasive on f18v. The base on f21v is a small loop. I included f21v because of the writing alone.</p>
{grid(tile(212,'#212 · f102r2'),tile('H033','Saved · f18v'),tile('H039','Text rival · f21v'),cn='three hero')}
<p>The five lines above <a href="#d212">#212</a> and <a href="#d213">#213</a> contain two pairs of consecutive groups also recorded on f18v. The panels below align corresponding passages. The order down the page reverses on f18v. Tap an image for the original pixels or an ink number for the visual book.</p>
<h3>The first pair · two cups or a bar?</h3>
{grid(ink('band','f102r2 · segment 34'),ink('herb','f18v · segment 9'),ink(4200204,'f21v · segment 2'),cn='three')}
<p>In each half, look just after the two tall strokes. <b>●●</b> means two separate cups. <b>◆</b> means a bar over two feet. The visual book gives separate cups followed by a bar at just two locations in this frame, f102r2 and f18v. The photographs weaken the claim. On f18v the bar in the second half looks interrupted. On f102r2 the last tail fades, and the tall sign with a left eye comes second. On f18v it comes first.</p>
<h3>The second pair · a different ending</h3>
{grid(ink(18003608,'f102r2 · segment 36'),ink(3600704,'f18v · segment 7'),ink(4200307,'f21v · segment 3'),cn='three')}
<p>The second pair recurs on six botanical panels. The last strokes on the small page approach the fold. Of 129 botanical panels, only f18v matches two distinct pairs from this paragraph in the book’s grouping, allowing doubtful spaces. If the bar in the first pair can vary, <b>f21v has both pairs in the same order as f102r2</b>. Even the first pair appears again near the top of f18v with both bars in the book. These look like recurring ways of writing a passage. The evidence cannot assign either pair to this root.</p>
<details><summary>Inspect all 19 comparisons with cup joins left open</summary><p>Two independent readers examined the <a href="readers/heads.md">upper eyes</a> and <a href="readers/cups.md">cup tops</a> separately. S means separate, B a shared bar, B* a bar with an unusual foot and ? unresolved. Each photograph has the visual book’s signs underneath. The reader’s assessment follows. Left eye records whether an enclosed loop appears on the left of the tall pair in each cluster. The top arrangement agrees within 16 windows. Only 11, 12 and 18 remain open. Checks 11 and 19 overlap.</p>{echo_gallery()}</details>
<p class="ref"><a href="readers/running-a.md">First inspection</a> · <a href="readers/running-b.md">Second inspection</a> · <a href="other-pairs.tsv">Other occurrences</a> · <a href="pair-check.tsv">With and without the bar distinction</a> · <a href="windows.tsv">Search across gaps</a> · <a href="consecutive.tsv">All panel comparisons</a></p></section>
<section id="captions"><div class="kicker">02 &nbsp; / &nbsp; Short inscriptions</div><h2>Two apparent hits depend on the spaces</h2>
<p>Of the 28 drawings, 12 offer one complete run at a likely location. Four more have uncertain placement or spacing. Three have unreadable parts, one has a possible split and eight give us no usable isolated inscription. A run is a stretch of ink separated in the visual book. We do not know if it is one word.</p>
{grid(ink('d84','#84 · beside the cut neck'),ink(2200107,'f10v · first line'))}
<p>Only <a href="#d84">#84</a> hits among the first 12. The next two signs on f10v are close enough to continue it. This short sequence occurs as a whole on 58 of 129 botanical panels. In 6,030 of 9,999 shuffles at least one caption hit its assigned page.</p>
{grid(ink('d175','#175 · right of the pointed tips'),ink(4800206,'f24v · line 2'),ink(4800403,'f24v · line 4'),cn='three')}
<p>Adding the four uncertain cases gives one more hit, <a href="#d175">#175</a>. Its third shape may be a short-legged pocket. That alternate reading gives no whole hit here. The book’s version occurs on 42 panels. Neither f24v occurrence has firm gaps on both sides. <a href="readers/boundaries.md">Check the measured spaces</a>.</p>
<details><summary>Why does the live counter show zero repeats for these saves?</summary><p>The gallery uses the original caption index. For #84 that index took the end of the paragraph above together with the separate label. Our review tests the inscription beside the cut neck on its own. We also move #108 to doubtful spacing. The number of main cases stays at 12, but the list changes. #175 remains outside the main count because it could belong to the neighbouring drawing. Both methods return zero with firm spacing.</p></details>
<h3>What a nearby repeat looks like</h3>
{grid(ink('repeat','f99r · above and to the right of #84'),ink('neighbours','f99r · the two short groups around #84'))}
<p>The six shapes above the next cut stem closely repeat the line immediately above. They could be a caption repeated in prose or a repetition at the paragraph edge. The two shorter groups around #84 also share their ending. Neighbouring ink supplies genuine repetitions without fixing which drawing they name. <a href="readers/doubles.md">Compare the double occurrence on f102v</a>.</p>
<details><summary>#234 · one hairline changes the opening</summary>{grid(ink('left','By the first plant'),ink('right','By the neighbouring plant'))}<p>Both read alike in the book. Look for the descending line from the first ring in the left image. Keeping G54 as an alternative here removes the apparent exact repetition. Neither version gives a whole hit on f93r.</p></details><p><b>Can ▲ mean root?</b> It occurs in all eight root captions and all four leaf captions of the main set. Across 67 readable gallery labels, the counts are 27 of 31 roots and 31 of 36 leaves. Opening with ▲ is more common for roots here, 19 of 31 versus 12 of 36, but that still misses 12 roots and picks up 12 leaves. <a href="controls.tsv">Inspect the controls</a>.</p></section>
<section id="paired"><div class="kicker">03 &nbsp; / &nbsp; Four repeat choices</div><h2>Two drawings, one proposed plant</h2>
<p>Only three of the four pairs have a possible label on both sides. None gives us the same complete caption twice.</p>
{grid(ink('d93','#93 → f37r'),ink('d124','#124 → f37r'))}
<p><b>f37r.</b> This is the only shared two-sign opening among the eligible leaf comparisons on different scans. The same two shapes occur somewhere inside a run on all 129 botanical panels. The end of #93 is faint and the two drawings had different rivals. Filling the gap from #124 would assume the conclusion.</p>
<details><summary>#93 · the leaf points to f37r, the roots suggest f54r</summary>
{grid(tile(93,'#93 · f99r'),tile('H071','Leaf · f37r'),tile('H108','Other root · f54r'),cn='three')}
{grid(ink('d93','Unresolved ending'),ink(7301103,'f37r · open return'),ink(10701303,'f54r · loop and tail'),cn='three')}
<p>The <a href="../../plant-label-index/README.md">older root comparison</a> led to f54r. Look at the final mark next to the stem. I lean towards a small high eye. I cannot follow a full descending stroke. Reading it as G799 finds three whole hits on f54r, none on f37r. G63 finds one on each. A choice between the two would decide the result in advance. <a href="rivals.tsv">Five passages</a>.</p></details>
{grid(ink('d129','#129 → f90r2'),ink('d192','#192 → f90r2'))}
<p><b>f90r2.</b> Both have ■▲ inside and ◈ at the end, but their beginnings differ. The reverse search picked #192 for the discs. Fresh readers in both directions linked #129 to f26r, a page saved for #160.</p>
{grid(ink('d94','#94 → f18v'),ink('d212','#212 → f18v'))}
<p><b>f18v.</b> Both begin with ■ and contain ✦◈. The longer inscriptions diverge. The more distinctive root is #212. One part of the doubled passage above it occurs in the <a href="ink/earlier.png">paragraph below #94</a>. That piece also occurs on 24 botanical panels.</p>
{grid(tile(152,'#152 · flower head'),tile(213,'#213 · root'),ink('d213','#213 → f23r'),cn='three')}
<p><b>f23r.</b> The root is a stronger comparison than the head. #152 has no separate caption. The fold cuts through the end beside #213. <a href="repeated.tsv">All repeated targets and comparison pairs</a>.</p></section>

<section id="paragraphs"><div class="kicker">04 &nbsp; / &nbsp; The paragraphs</div><h2>Does the paragraph find the large page?</h2>
<p>For each drawing, count distinct shared groups of at least three outlines. To rank pages, give less weight to common groups. With firm gaps we found 27 matches in total. Shuffling the proposed pages among drawings of the same part gave 35.5 on average. Allowing doubtful gaps gave 152 against 160.6 expected. Neither search generally recovered the saved pages.</p>
<h3>#80 · first place depends on spacing</h3>
{grid(ink(17500606,'f99r · below #80'),ink(10100805,'f51r · line 8'))}
<p>Allowing doubtful gaps gives ten shared forms and ranks f51r first of 129. With firm boundaries only one survives and the page ties at 35th–42nd. The paragraph also serves #84. This is worth keeping as a drawing comparison. The first-place score alone does not give a meaning.</p>
<h3>#192 · a rare six-sign sequence</h3>
{grid(ink('discs2','f101v · below several drawings'),ink('discs','f90r2 · beside the stems'))}
<p>These have firm gaps. Only one other botanical panel has the full projected sequence, f87v. But it occurs again <a href="ink/18003701.png">above the two long roots</a> and on f102v2, and the final loop in the left image is faint. We cannot assign it specifically to the round leaves.</p>
<details><summary>#159 · the rarest shared form with doubtful spaces</summary>{grid(ink('trace','f101r · shared paragraph'),ink('trace2','f54v · segment 7'))}
<p>This is the only one of 129 botanical panels with the complete projected run. The two examples have doubtful boundaries on opposite sides. The same projection also occurs on scan 123. A second page can contain a rare run even when the plant link is weak.</p></details>
<h3>#203 and #204 · one block, two plants</h3>
{grid(ink(18002102,'f102r1 · above the pair'),ink(7402302,'f37v · proposed for #203'),ink(401804,'f1v · proposed for #204'),cn='three')}
<p>The same pair of groups occurs on both pages and on 22 other botanical panels. It cannot pick the proposed nightshade out of the pair. Across nine rows with two saved drawings, just two rows give a distinct firm hit for each page. Both follow drawing order. Allowing uncertain spaces gives three forward, three reversed and three missing.</p>
<p class="ref"><a href="order.tsv">Row order</a> · <a href="rank.tsv">All ranks</a> · <a href="shuffle.tsv">Shuffle results</a> · <a href="common.tsv">Shared forms</a> · <a href="README.md">Limits and further tests</a></p></section>
<section id="all"><div class="kicker">05 &nbsp; / &nbsp; Evidence by drawing</div><h2>All 28 saved comparisons</h2>
<p>Each red oval marks the selected part. Select either drawing to open the comparison. The signs beneath each ink detail follow the frozen visual book. Reader doubts are recorded alongside. The tables rank the saved page by shared writing, among all 129 botanical panels and among the five original suggestions for this part. Ranges include ties. A range of 1–129 means the writing did not distinguish any page.</p>
<div class="jump">{''.join(link('#d'+str(i),'#'+str(i)) for i in pairs)}</div>
{''.join(article(i) for i in pairs)}</section>
<footer><h3>Check the evidence</h3>
<p><a href="README.md">Study notes and reproduction</a> · <a href="../last-pairs/originals/comparisons.tsv">Unchanged export</a> · <a href="passages.tsv">Ink IDs, variants and boxes</a> · <a href="captions.tsv">Alternative captions</a> · <a href="sources.tsv">Yale register</a> · <a href="crops.tsv">Crop coordinates</a> · <a href="../../dictionary/10-review/visual/reader-guide/key.png">Sign key</a> · <a href="#top">Back to top</a></p></footer></main></body></html>"""
if __name__=='__main__':
    assert set(pairs)==set(notes) and len(cups)==len(heads)==19
    save('sources.tsv',[dict(s,file='../'+s['file']) for s in sources.values() if 3<=int(s['order'])<=205])
    save('drawings.tsv',[dict(id=i,**t,category=label(i),captions=ids(captions[i]),block=ids(adjacent(i)),alternatives=' '.join(map(str,other.get(i,[])))) for i,t in pairs.items()])
    Path('index.html').write_text(report())

