"""Publish a static, local evidence register from the readers' TSVs. No book edits."""
from register import *
from html import escape as E
from measure import more,R
from PIL import Image,ImageDraw,ImageFont
import gzip
pages=D/'pages'
pages.mkdir(exist_ok=True)
coverage=read(D/'coverage.tsv')
notes=read(D/'evidence.tsv')
events=defaultdict(list)
for n in notes:events[n['book'],n['view']].append(n)
glyphs=json.loads(raw.read_text().split('=',1)[1].strip().rstrip(';'))
def link(url,name,css=''):
    return f'<a class="{css}" href="{E(str(url),quote=True)}">{E(str(name))}</a>'
def signs(text):
    def char(c):
        return glyphs['variants'].get(c,{}).get('symbol') or glyphs['key'].get(norm(c),'?')
    sample=''.join(char(c) if c!='/' else '  ' for c in text.split())
    return f'<span class="forms" aria-label="{E(text)}">{sample}</span><small>{E(text)}</small>'
def save(name,title,content):
    prefix='../' if '/' in name else ''
    def nav(a,b):return link(prefix+a,b)
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} · MS 408</title><link rel="stylesheet" href="{prefix}../font/forms.css"><link rel="stylesheet" href="{prefix}study.css"></head>
<body><header><div>{nav('index.html','MS 408   /   Evidence register')}<nav>{nav('index.html#find','Search')}{nav('index.html#books','15 collections')}{nav('tests.html','Reading tests')}{nav('ink.html','Ink checks')}{nav('vessels.html','Vessels')}{nav('index.html#data','Data')}</nav></div></header>
<main>{content}</main><footer>{nav('index.html','Findings')} · {nav('../manuscript-shelf/sources.tsv','Shelf provenance')} · {nav('../dictionary/10-review/corpus/sources.csv','Yale provenance')} · {nav('../parallel/index.html','Visual book')} · {nav('../font/index.html','MS 408 Forms')}<br>Numbers for shelf views begin at 1. Boxes use left, top, right, bottom in the original image, in pixels. Select a photograph to enlarge it.</footer></body></html>'''
    (D/name).write_text(html)
def img(path,desc,to=None):
    return f'<a href="{E(to or path)}"><img loading="lazy" src="{E(path)}" alt="{E(desc)}"></a>'
def figure(path,desc,caption='',to=None):
    return f'<figure>{img(path,desc,to)}<figcaption>{E(desc)} {caption}</figcaption></figure>'
def fol(s):return 'f. '+Y[int(s)]['yale_label']
def yale(s,pre='',first='',part='0'):
    s=int(s);v=Y[s]
    links=[link(pre+'../../'+v['file'],'TIFF'),link(v['yale_original_url'],'Yale')]
    if first:links.append(link(f'{pre}../reading-book/index.html#{s}/{first}/{part}','Reading book'))
    links.append(link(f'{pre}../parallel/index.html#{s}'+(f'/0/{first}'+(f'/{part}' if str(part)!='0' else '') if first else ''),'Visual book'))
    return ' · '.join(links)
def yfig(obj,pre='',k=None):
    if obj in art:
        s,b=artbox(obj);path=pre+f'../herbal-index/views/{obj}.jpg'
        name=f"{obj} · {art[obj]['folio']} · {art[obj]['box']}"
    else:
        s=int(str(obj).split(':')[-1]);path=pre+f'../parallel/plates/{s:03}.jpg';name=fol(s)
    mix=' · '+link(f'{pre}../manuscript-shelf/books/{k[0]}.html#{k[1]}/{s}','Compare full pages') if k else ''
    return figure(path,name,'<br>'+yale(s,pre)+mix)
def history(k,pre=''):
    v=views[k]
    return ' · '.join([link(pre+'../manuscript-shelf/'+v[a],b) for a,b in [('image','Full view'),('original','Local original')]]+[link(v['source_url'],'Online source'),link(pre+f'../manuscript-shelf/books/{k[0]}.html#{k[1]}','Shelf')])
def ref(b,n,label=''):
    return link(f'pages/{b}.html#v{n}',label or f"{books[b]['shelfmark']} · {n}")
def hfig(b,n,num=None):
    k=(b,str(n));v=views[k]
    a='../manuscript-shelf/'+v['image'] if num is None else events[k][num-1]['crop']
    return figure(a,v['shelfmark']+' · '+v['label'],ref(b,n,'Evidence')+' · '+history(k))
def tab(head,body,cls=''):
    return '<div class="wide"><table class="'+cls+'"><thead><tr>'+''.join('<th>'+E(c)+'</th>' for c in head.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in body)+'</tbody></table></div>'
def readerpage(b):
    meta=books[b];rows=[r for r in coverage if r['book']==b]
    ids=sorted(set(r['reader'] for r in rows))
    body=f'''<p class="over">{E(meta['shelfmark'])} · {E(meta['origin'])}</p><h1>{E(meta['title'])}</h1>
    <p>{len(rows)} views · {sum(r['scale']=='close' for r in rows)} inspected closely · {sum(int(r['entries']) for r in rows)} evidence records</p>
    <p>{' '.join(link('../readers/'+i+'.md','Reader notes · '+i,'tag') for i in ids)} {link('../../manuscript-shelf/books/'+b+'.html','Browse images','tag')}</p>
    <p class="sm">View numbers refer to the local shelf. “Survey” denotes a contact sheet inspection. “Close” denotes a return to the image at reading scale. Additional collation is recorded separately. Brackets can mark abbreviation expansions or uncertain readings. Ellipses indicate omissions. A dash means no text is supplied. Translation and proposed test are the reader’s own.</p>
    <details><summary>Jump to a view</summary>{' '.join(link('#v'+x['view'],x['view']+(' •' if int(x['entries']) else ''),'tag') for x in rows)}</details>'''
    for r in rows:
        k=b,r['view'];v=views[k]
        body+=f'''<article id="v{k[1]}"><div class="shelf">{img('../../manuscript-shelf/'+v['thumb'],v['label'],'../../manuscript-shelf/'+v['image'])}
        <div><h3>{link('#v'+k[1],k[1]+' · '+v['label'])}</h3><span class="over">{E(r['class'])} · {E(r['scale'])} · {E(r['reader'])}</span>
        <p>{E(r['observation'])}</p><small>{history(k,'../')} · {link('#','Back to top')}</small></div></div>'''
        for a in events[k]:
            detail=figure('../'+a['crop'],'Detail · '+a['box'])
            if a['yale']!='-':right=''.join(yfig(x,'../',k) for x in a['yale'].split())
            else:right=figure('../../manuscript-shelf/'+v['image'],'Full page for context')
            body+=f'''<div class="paper" id="{a['ref']}"><div class="over">{link('#'+a['ref'],a['ref'])} · {E(a['kind'])} · {E(a['observer'])}</div>
            <div class="gallery"><div>{detail}'''
            if a['original']!='-':body+=f'''<blockquote dir="auto">{E(a['original'])}</blockquote><h4>Working translation</h4><p>{E(a['translation'])}</p>'''
            body+=f'''</div><div class="grid">{right}</div></div><h4>Observation</h4><p>{E(a['observation'])}</p>
            <div class="twos"><div><h4>Competing reading</h4>{E(a['alternative'])}</div><div><h4>Proposed test</h4>{E(a['test'])}</div></div>
            <p class="sm"><b>Confidence</b> · {E(a['confidence'])}<br>{link('../'+a['file'],'Original record')} · row {a['row']} · {link('../tests.html','Study results')}</p></div>'''
        body+='</article>'
    save(f'pages/{b}.html',meta['shelfmark'],body)
def searchdata():
    data=[]
    for r in coverage:
        b,n=r['book'],r['view']
        digest=books[b]['shelfmark']+' · '+n+' · '+r['label']
        data.append([f'pages/{b}.html#v{n}',digest,r['scale'],r['class']+' · '+r['observation']])
        for a in events[b,n]:
            data.append([f'pages/{b}.html#'+a['ref'],digest,'evidence',' '.join(a[x] for x in ['kind','translation','original','observation','alternative','test','yale'])])
    (D/'find.js').write_text('const indexRows='+json.dumps(data,ensure_ascii=False)+';\n')
scans=read(R/'passages.tsv')
placements=read(R/'placements.tsv')
vessels=read(D/'vessels.tsv')+read(D/'vessels-late.tsv')
@lru_cache(maxsize=1)
def yimage(s):
    return Image.open(A.parent/Y[s]['file'])
@lru_cache(None)
def shot(s,box,pad=20):
    s=int(s)
    path='details/y-'+str(s)+'-'+box.replace(',','-')+'-'+str(pad)+'.jpg'
    l,t,r,b=map(int,box.split(','))
    w,h=int(Y[s]['width']),int(Y[s]['height'])
    assert 0<=l<r<=w and 0<=t<b<=h,(s,box)
    area=(max(0,l-pad),max(0,t-pad),min(w,r+pad),min(h,b+pad))
    yimage(s).crop(area).convert('RGB').save(D/path,quality=96,subsampling=0)
    return path
def yshot(x,pad=22):
    s=int(x['scan']);box=x['box']
    loc=' · '+x['first']+'–'+x['last'] if x.get('first') else ''
    return figure(shot(s,box,pad),fol(s)+loc+' · '+box,'<br>'+yale(s,'',x.get('first',''),x.get('part','0')))
def hit(first):
    return next(x for x in scans if x['first']==str(first))
def pair(first,second):
    return '<div class="twos">'+yshot(hit(first))+yshot(hit(second))+'</div>'
def plate(name,items,w=910):
    # Source pixels only. Resample each strip proportionally for comparison.
    rows=[]
    for label,s,box in items:
        im=Image.open(D/shot(s,box,12))
        rows.append((label,im.resize((w,round(im.height*w/im.width)),Image.Resampling.LANCZOS)))
    result=Image.new('RGB',(w+40,20+sum(im.height+64 for _,im in rows)),'#f8f6ef')
    draw=ImageDraw.Draw(result)
    font=ImageFont.truetype('DejaVuSans.ttf',20)
    y=4
    for label,im in rows:
        draw.text((20,y+16),label,fill='#1d433b',font=font)
        result.paste(im,(20,y+48));y+=im.height+64
    result.save(D/(name+'.jpg'),quality=95,subsampling=0)
def photos():
    for name,ids in [('label',[181119001,96005001,199006011]),('water',[136052017,153010019]),('vervain',[7024002,182003028,186019002,186019010])]:
        z=[hit(i) for i in ids]
        plate(name,[(fol(x['scan'])+'    /    '+x['kind']+' '+x['row']+'    /    '+x['first']+' – '+x['last'],x['scan'],x['box']) for x in z],810 if name=='water' else 660)
    plate('edge',[('f. 102r    /    exposed strip on scan 180',180,'4640,3135,4942,3200'),('f. 103r    /    last line on scan 183',183,'1903,3098,2206,3175')],660)
def inkpage():
    body='''<p class="over">Photographic validation</p><h1>What the readers saw</h1><p class="lead">These observations were made from the ordinary colour images with an illustrated guide. Each reading is preserved before any reconciliation.</p>
    <p>These are selected passages, including positive cases and controls. They cannot measure the overall accuracy of the index. The displayed group numbers are each reader’s own proposals. Brackets, question marks, and joins preserve their doubts and groupings. The photographs take priority. No saved dictionary decision was changed.</p>'''
    files=[('Open readings and containers',['../inkstudy_a','../inkstudy_b','ink_focus']),('Star starts and controls',['reserve_one','reserve_two']),('Which leaf carries the text?',['reserve_labels_a','reserve_labels_b']),('Plant and ingredient repetitions',['sequence_a','sequence_b','sequence_c']),('Four runs near pools',['water_one','water_two']),('Two further comparisons',['ink_compare_one','ink_compare_two']),('Long and short label candidates',['group_long','group_cross','group_late'])]
    body+='<p>'+''.join(link('#set'+str(j),t,'tag') for j,(t,_) in enumerate(files))+'</p>'
    for j,(title,names) in enumerate(files):
        items=defaultdict(list)
        for nm in names:
            f=(D/'validate'/(nm+'.tsv')).resolve()
            for a in read(f):items[a['scan'],a['box']].append((f,a))
        body+=f'<section id="set{j}"><h2>{E(title)}</h2>'
        for (s,box),group in items.items():
            body+='<article>'+yshot(group[0][1],50)+'<div class="grid">'
            for f,a in group:
                body+=f'''<div><h4>{link(f.relative_to(D).as_posix(),f.stem+' '+a.get('id',''))}</h4>
                <p class="sm wrap">{E(a['codes'])}</p><p>{E(a['observation'])}</p><p>{E(a.get('context',''))}</p>
                <p><b>Alternative</b> · {E(a['alternative'])}</p><small>{E(a['confidence'])}</small></div>'''
            body+='</div></article>'
        body+='</section>'
    save('ink.html','Independent readings',body)
def vesselpage():
    content=f'''<p class="over">Ingredient panels</p><h1>Writing on the vessels</h1>
    <p class="lead">Of 45 complete vessels, 16 carry internal writing in 19 indexed rows. Only four rows have a reading at every position. None of those four repeats exactly in the large plant text.</p>
    <p>The inventory separates a mark within the painted outline from a short text beside it. Confidence here concerns attachment. Proximity alone cannot tell us whether the words name a substance, vessel, plant, or a preparation. X numbers denote lookalikes. Overlapping photographs of the same vessel count once.</p>
    <p>{link('vessels.md','First panels')} · {link('vessels-late.md','Last panels and overlaps')} · {link('results/placements.tsv','All 237 indexed rows')} · {link('ink.html#set0','Independent readings')}</p>
    <div class="three">{hfig('ljs62',4,1)}{yshot(next(x for x in vessels if x['object']=='V19'))}{hfig('ljs46',70,1)}</div>
    <p>The straps in LJS 62 and the side roots attached to the cylinder in LJS 46 give two ways the resemblance can mislead. The central example carries lettering on the oval itself. Compare the glass or glazed earthenware vessel buried in sand in {ref('ljs236',375)}. That passage gives a vessel a role in making the oil, without giving us a picture key.</p>
    <p>{' '.join(link('#'+v['object'],v['object'],'tag') for v in vessels)}</p>'''
    for v in vessels:
        rows=[x for x in placements if x['object']==v['object']]
        content+=f'''<article class="gallery" id="{v['object']}"><div>{yshot(v,22)}</div><div><h3>{v['object']} · {E(v['confidence'])}</h3>
        <p>{E(v['observation'])}</p><p><b>Alternative</b> · {E(v['alternative'])}</p><small>Nearby · {E(v['nearby'])} &nbsp; Candidate box · {E(v['label_box'])}</small>'''
        for x in rows: content+=yshot(x,8)+signs(x['actual'])
        content+='</div></article>'
    save('vessels.html','Vessels',content)
def source_links(text):
    links=[]
    for b,numbers in re.findall(r'([a-z0-9_]+) ([0-9,–]+)',text):
        for v in numbers.split(','):
            num=v.split('–')[0]
            links.append(ref(b,num,books[b]['shelfmark']+' · '+v))
    return ' &nbsp; '.join(links)
def testpage():
    c={(x['id'],x['sample'],x['scope']):x for x in read(R/'counts.tsv')}
    pos=read(R/'positions.tsv');decisions={x['id']:x for x in read(D/'decisions.tsv')}
    records=[];toc=[];items=''
    for q in read(P/'queries.tsv'):
        k=q['id'];a=c[k,'all','continuous'];b=c[k,'holdout','continuous']
        j=decisions[k]
        stats=dict(**{v:a[v] for v in ('exact','scans','one_strict','fold_G3','fold_all','one_base')},trial=c[k,'all','trial']['exact'],whole_label=c[k,'all','label']['exact'],source_run=c[k,'all','group']['exact'],reserve=b['exact'],reserve_extra=b['one_strict'])
        records.append(dict(**q,**stats,decision=j['decision'],reason=j['reason']))
        toc.append([link('#'+k,k+' · '+q['reading']),a['exact'],a['one_strict'],stats['trial'],stats['whole_label'],b['exact'],j['decision']])
        grid=tab('Sample|Extent|Literal|Scans|G3 pooled|All pooled|One extra slot, literal|One extra slot, pooled',[[s,scope]+[c[k,s,scope][f] for f in ('exact','scans','fold_G3','fold_all','one_strict','one_base')] for s in ('all','fit','holdout') for scope in ('continuous','group','trial','label')])
        parts=[p for p in pos if p['id']==k and p['sample']=='all']
        if parts:grid+=tab('Slot|Extra literal|Extra pooled|Open in target|Tentative',[[p[l] for l in ['slot','strict_extra','base_extra','unclear','tentative']] for p in parts])
        items+=f'''<article class="paper" id="{k}"><span class="over">{k} · Proposed sense</span><h2>{E(q['reading'])}</h2>
        {signs(q['query'])}<p><b>Prediction</b> · {E(q['target'])}</p><small>{source_links(q['source'])}</small>
        <p><span class="finding">{E(j['decision'])}.</span> {E(j['reason'])}</p>
        <details><summary>Counts for each boundary and wildcard position</summary>{grid}</details>{link('#list','Back to all tests','tag')}</article>'''
    table(R/'assessment.tsv',records)
    body=f'''<p class="over">Predictions before release · 34 reserved scans</p>
    <h1>Which readings travel?</h1>
    <p class="lead">Two predictions about the beginning of entries held up. No proposed meaning survived a comparison with the strongest alternative.</p>
    <p>The historical sources suggest possible meanings. None supplies a bilingual key. Botanical names are working assignments. Each link opens the relevant page in the register, including the first page when a range is given.</p>
    <p>{link('predictions/design.md','Design')} · {link('predictions/requirements.md','Requirements')} · {link('predictions/queries.tsv','Frozen queries')} · {link('predictions/frozen.sha256','Checksums')} · {link('results/assessment.tsv','All outcomes')}</p>
    <section id="list"><h2>27 candidate readings</h2>
    <p>The count in “+1” is <em>additional</em>. It permits exactly one changed known position anywhere in the sequence. A question mark uses that allowance. For those two queries, zero literal matches is by design. A one-position wildcard for a one-sign query conveys no information.</p>
    {tab('Proposed reading|Literal|+1|Trial units|Whole labels|Reserve literal|Assessment',toc)}
    <h3>How to count a match</h3>
    <p>The source is the current {link('../reading-book/index.html','reading book')}, checked against the shared inventory. We searched 176,329 positions on 204 scans with text, across 213 scans. Of these positions 2,803 remain open. Joined locations count once. G13 is expanded into a pocket, any free slants and a bowl. Exact figures exclude windows containing open or tentative target positions. Numbers refer to recorded positions, not known letters. A literal match can still conceal different tips where the book has no variant assignment.</p>
    <p>Continuous windows stay inside one physical row, including labels, turned passages and circular text at the book’s existing cut. No wrapping, insertions or deletions. The separate {link('ratings/README.md','wheel test')} also rotates rings. “Group” requires a complete indexed run. “Trial” requires a complete proposed unit from the book. “Label” requires an entire label row. These rules use the same ink. They do not independently establish word breaks.</p>
    <p>Pooling first removes G3 distinctions alone, then all recorded variant suffixes. The pooled wildcard counts additional base mismatches only. The literal and pooled columns overlap and should never be summed. Full locations retain split parts and incomplete composites. Open and tentative counts are separate diagnostics and can overlap.</p>
    <p>Reserve scans were 87–96, 127–131, 151–154, 179–182 and 195–205. These passages were withheld from this round of text selection. Prior indexing, division work, illustrations and page layout were already known. Independent readers checked selected photo boxes without seeing the proposed readings. No claim of an untouched historical corpus is possible.</p>
    <p>{link('results/contexts.tsv','Occurrences by section')} · {link('results/positions.tsv','Every slot')} · {link('results/locations.tsv.gz','All matches and close calls')} · {link('results/entries.tsv','Line beginnings')} · {link('results/roots.tsv','Root labels')} · {link('results/tandem.tsv','Doubled units')}</p></section>{items}'''
    save('tests.html','Reading tests',body)
def labelpage():
    rows=read(R/'plant-summary.tsv');body='''<p class="over">Ingredient panels · All rows</p><h1>Which labels return in plant text?</h1>
    <p>Each row represents one passage in the visual book, so the same form can occur more than once. Follow a row to the ink and choose a scan number for a matching passage. “Both” requires the entire hit to be a complete source run and a complete trial unit. “+1” gives additional hits with one changed position. For a single unknown the same slot must be filled. Multiple unknowns and the exposed edge are excluded.</p>'''
    bysrc=defaultdict(list)
    with gzip.open(R/'plant-hits.tsv.gz','rt') as f:
        for x in csv.DictReader(f,delimiter='\t'):
            if not x['strict_diff']:bysrc[x['source']].append(x)
    body+=tab('Label|Placement|Positions|Literal|Both|+1|Pooled|Literal examples by scan',[
        [link('../reading-book/index.html#'+x['scan']+'/'+x['first']+'/0',x['scan']+' · '+x['row']),
         x['object']+' · '+x['attachment']+' · '+x['status'],x['length'],*([x[k] for k in ['exact','both','one_extra','pooled']] if x['status'] in ['known','open'] else ['–']*4),
         ' '.join(link('../reading-book/index.html#'+s+'/'+z['first']+'/'+z['part'],s) for s,z in {z['scan']:z for z in bysrc[x['first']]}.items())] for x in rows])
    save('labels.html','All labels',body)
def home():
    counts=read(R/'distinct.tsv')
    def row(n):
        by={x['rule']:x['distinct'] for x in counts if int(x['length'])==n and x['pure']=='1'}
        return [f'{n} or more']+[by[f] for f in ('all','literal','intact','one','base','base_one')]
    totals=tab('Positions|Labels|Exact|Both boundaries|Up to one|Pooled|Pooled + up to one',[row(n) for n in (4,5,6,7,8)],'num')
    pairs=tab('Collection|Work|Views|Close|Records',[[link('pages/'+b+'.html',x['shelfmark']),E(x['title']),x['views'],sum(a['scale']=='close' for a in coverage if a['book']==b),sum(n['book']==b for n in notes)] for b,x in books.items()])
    short=lambda name,file:link(file,name,'tag')
    intro=f'''<p class="over">The new shelf · 15 collections · 2,854 views</p>
    <h1>What repeats across the manuscript?</h1>
    <p class="lead">A label tucked under a toothed leaf returns beside a painted flower, in two circles and on a starred page. Four of those copies suggest the same place to divide it. The words themselves remain unread.</p>
    <div class="line">{short('The ten positions','#label')}{short('Vervain','#vervain')}{short('A canister','#jar')}{short('Nineteen positions','#water')}{short('Star openings','#star')}{short('Historical comparisons','#historical')}{short('Search the register','#find')}</div>
    <section id="label"><div class="twos"><div><h2>The gap after six</h2>
    <p>The label on f. 102v fits between a long orange root and a toothed leaf. On f. 48v look immediately right of the flower in line 3. Both independent readers found the same closed oval, two tall stems, two open cups, another oval and a hook. An arch, two short slants and a returning bowl follow. On the plant page there is about 32 pixels of clear ground before the arch. On the label the hook and arch nearly touch.</p>
    {signs('G87 G3 G296 G296 G87 G63 / G57 G8 G8 G9')}
    <p>The division above is a proposal. All four other copies that start and end at indexed boundaries divide here. The first six positions occur as a run 25 times outside ingredient pages, the last four 407 times. The halves also occur in reverse twice. A pair of reusable units is more plausible than a unique plant name.</p></div>
    {figure('label.jpg','Three details at matched widths. Read the gap before the last four positions.','Scale varies by photograph.')}</div>
    <p><b>What could overturn this?</b> The gap might simply accommodate a stroke. The first two readings favour a free left tip. On f. 113r a reader sees a small loop. Six literal book hits therefore do not establish six identical drawings. The picture comparison is also weak. The long leaf and taper on f. 102v differ from the many lobed blades and branching root on f. 48v.</p>
    <div class="twos">{yfig('F231')}{yfig('H097')}</div>
    <details><summary>Inspect all six book hits and check their boundaries</summary><div class="twos">{''.join(yshot(x) for x in scans if x['id']=='L10')}</div>
    <p>One further copy, scan 156, begins within a longer run. The two ring pictures keep their original orientation. The search was exploratory, after the reserve was opened. The reader on scan 130 leaves one slant uncertain. The displayed ten positions include four expanded parts of one indexed composite.</p></details>
    <p>{link('ink.html#set6','Independent readings')} · {link('results/boundaries.tsv','Every candidate split')} · {link('results/passages.tsv','Windows and neighbours')} · {link('results/post/counts.tsv','Post-search tests')}</p>
    <h2>How much does a wildcard add?</h2>{totals}
    <p>The first row counts 168 different fully assigned strings from 179 detached rows at least four positions long, excluding writing inside vessels and a duplicated strip. One changed position anywhere adds 64 strings to the 71 exact ones. Four positions is a reporting threshold. The longer rows show how much depends on short, common forms. Of the 71 exact strings, 41 occupy a complete indexed run and 36 also match a full trial unit.</p>
    <p>“Both boundaries” requires a hit that fills one indexed run and one trial unit. “Pooled” removes variant distinctions at matching time only. Target windows run through individual lines of full plant text, without crossing line ends. Excluding mixed scan 164 leaves these distinct counts unchanged. These are counts of different source strings with a match, never sums of repeated windows.</p>
    <p>{link('labels.html','Inspect all 237 indexed rows')} · {link('results/distinct.tsv','All lengths and denominators')} · {link('results/plant-hits.tsv.gz','Locations and changed positions')} · {link('results/pair-tests.tsv','39 picture pair tests')}</p>
    <details><summary>Did the words connect the pictures that readers paired?</summary>
    <p>Of 39 plant and fragment comparisons, several have no assignable caption. Only one pair gives a literal match. A four-position label loosely assigned to F190 also occurs on H075, f. 39r, inside a longer group. The same four positions occur on 46 plant scans. A fresh reader saw a closed oval in the third position where the book has a pocket with a short leg. The alternate reading has no exact match on f. 39r. The link fails both specificity and agreement on the ink.</p>
    <div class="twos">{yshot(read(D/'validate/group_long.tsv')[1])}{yshot(read(D/'validate/group_cross.tsv')[1])}</div>
    <p>{ref('sloane4016',190,'Historical lead')} · {link('ink.html#set6','Readings')} · {link('results/sensitivity/counts.tsv','Alternative search')}</p></details></section>'''
    herbal=f'''<section id="vervain"><h2>Vervain gives us more than one formula to test</h2>
    <p>Keep vervain as the working identification for f. 3r. Sloane names two kinds and gives other names, including a form of <i>peristerion</i>. Its spiked top and divided leaves differ from the close alternating red and green arches on f. 3r. The long stem in Yale ends where the root splays. The new shelf does not independently settle the identification.</p>
    <div class="three">{hfig('sloane4016',45,1)}{yfig('H004')}{hfig('canon408',143)}</div>
    <div class="twos"><div>{hfig('ljs236',95,1)}
    <blockquote>It[em] uerbena[m] trita da bib[er]e cu[m] / frigida statim eiciet fetu[m].</blockquote>
    <p>“Likewise, give ground vervain to drink with cold [water]. Immediately [she] will expel the fetus.” The following myrrh remedy repeats the outcome and adds “alive or dead”. This is a sequence about difficult delivery. The text alone does not establish a purpose of ending a pregnancy.</p></div>
    <div>{hfig('ljs236',376,1)}
    <blockquote>… be[r]bena cole radice e falla bollire nel uino … e uometara forte me[n]te …</blockquote>
    <p>“Vervain with the roots, and have it boiled in wine … and [the sick person] will vomit violently.” Here the heading is against every fever. These two examples distinguish a recurring plant name from a preparation and from the reported result.</p></div></div>
    <div class="twos"><div><h3>Seven positions on six scans</h3>{signs('G2 G296 G87 G63 / G2 G87 G54')}
    <p>Eight literal hits. The extra hits when each position is allowed to change in turn are <b>6, 0, 1, 11, 3, 0, 6</b>. That makes 35 in all, plus one unresolved window. Positions two and six add nothing. There is no G3 in this query.</p>
    <p>Readers working from separate pages found five open cup feet and a broad internal interval. Four hits are two complete units under both boundary methods, on ff. 3r, 15v, 17v and 102v. On f. 104v the sequence occurs twice on one line. The intervening bar may stop short of the shaft, so even its stored crossing is open to review.</p>
    <p>Both starred hits are in the initial sample. None reappeared on a reserved star page, and no whole label supplies this sequence. The case for a recurring phrase is stronger than the case for “ground vervain”.</p></div>
    {figure('vervain.jpg','The lower copy on f. 3r, the ingredient passage and two copies on one line.')}</div>
    <details><summary>All eight ink locations</summary><div class="twos">{''.join(yshot(x) for x in scans if x['id']=='RV')}</div></details>
    <p>{link('tests.html#RV','Prediction and counts')} · {link('ink.html#set3','Reader observations')} · {link('results/passages.tsv','Coordinates and intervals')}</p>
    <div class="twos">{hfig('cpp_10a_159',62,1)}<div><h3>A better test of “root”</h3>
    <p>Macer describes three roots with as many leaves for alternate-day fever. For quartan fever it gives twice two leaves with as many roots, boiled in wine. The order reverses. The menstrual instruction just before the vervain heading on {ref('cpp_10a_159',61)} belongs to the preceding plant.</p>
    <p>The f. 3r near match on lines 3–4 and 19–20 needs a gap merged and a division left open. The common middle term is also a line ending. Across the manuscript there were three matches to the order reversal and four to the unchanged order. No translation follows. {link('rootswap/README.md','Read the ink and Latin comparison')}.</p>
    <p>Two separate short “root” leads each occurred on three of 19 training root captions. Only one resolved close root caption remained to test in the reserve. Pooling G3 spread the first lead across many nonroots. This is poor evidence either way. {link('tests.html#RT','Root tests')}.</p></div></div></section>'''
    vf=next(x for x in read(R/'examples.tsv') if x['id']=='VF' and x['first']=='101013022')
    v22=next(x for x in placements if x['object']=='V22')
    jar=f'''<section id="jar"><h2>One inscription worth keeping open</h2>
    <p class="lead">Two readers put a descending pocket at the start of the bottom red vessel on f. 99r. That gives one matching complete run on f. 51r.</p>
    <div class="twos">{yshot(v22,40)}{yshot(vf,40)}</div>
    {signs('? G3 G296 G87 G54 G64 G75')}
    <p>The question mark is the saved reading. Filling it with G75 selects one among seven possible completions across the book. The two readers called the next tip looped or unclear. A third, reading only f. 51r, also found it unclear. The book has plain G3 on both, which records no tip decision. Confidence is moderate in the outline and low in the connection to a plant.</p>
    <div class="three">{yfig('F094')}{yfig('H102')}{yfig('H134')}</div>
    <p>The adjacent fragment has a broad root, a runner with angular leaves and fruit. The f. 51r plant has a twisted two-legged root and flowers. The better visual comparison, f. 96v, shares the pointed blades and hanging clusters, yet the seven positions next to the fragment fail to match there even with a wildcard and pooled variants. A vessel could contain a different ingredient or carry an instruction.</p>
    <p>{link('vessels.html','All 45 vessels')} · {link('ink.html#set0','Photograph readings')} · {link('tests.html#VF','Open search')} · {link('results/sensitivity/counts.tsv','Alternative tip tests')} · {ref('sloane4016',51,'A pictured vine')}</p>
    <h3>The spotted triplet</h3><div class="three">{hfig('ljs46',68,1)}{yfig('F120')}{hfig('ljs46',109,1)}</div>
    <p>The left drawing is actually labelled <i>Trifolio</i>. The six groups of three marked lobes give a better reason to test F120 than the number three alone. The Yale drawing has one marked group, a different base and a nearby label. Both readers tentatively supply a high hook in the second position. With that choice, 29 exact copies occur across 22 scans but none as an independent complete label. Keeping the question mark yields 295 possible completions. No second marked triplet was identified among the 238 small drawings. {link('tests.html#TC','Restoration test')} · {link('classes.tsv','Image classifications')}.</p>
    <h3>One false label removed from the comparison</h3>
    <div class="twos">{figure('edge.jpg','The same strokes under the edge on scan 180 and in the final row of scan 183.')}
    <div><p>The writing assigned by distance to F203 lies on a red vessel. The strip by F204 repeats the same outlines and gaps as the lower line of f. 103r. It belongs to the leaf behind f. 102r. Neither gives a separate name against which to check henbane or nightshade.</p>
    <p>Scan 180 · 4640,3135,4942,3200<br>{yale(180)}<br>Scan 183 · 1903,3098,2206,3175<br>{yale(183)}</p>{link('ink.html#set2','Placement checks')}</div></div></section>'''
    xw=next(x for x in read(D/'validate/ink_compare_one.tsv') if x['scan']=='85')
    water=f'''<section id="water"><h2>Four groups beside the pools</h2>
    {figure('water.jpg','f. 75v above, f. 84r below. Compare the single cup and then the two cups after the tall pairs.')}
    {signs('G87 G54 / G5 G296 G64 G75 / G1 G87 G3a G296 G64 G75 / G1 G87 G3a G296 G296 G64 G75')}
    <p>On f. 75v line 32 and f. 84r line 10 the same nineteen positions divide into four runs, even under the trial divisions. The last two runs differ by one extra low cup. The reader on f. 84r leaves that cup slightly uncertain. Both readers see free left tips. The pattern was discovered after reserve release and is an exploratory observation.</p>
    <div class="twos">{yshot(hit(136052017))}{yshot(hit(153010019))}</div>
    <div class="twos">{yshot(xw)}{yshot(read(D/'validate/ink_compare_one.tsv')[1])}</div>
    <p>One wildcard alone gives no new hit. Pooling G3 gives a third hit on f. 43r, starting inside a longer run. Both readers see a loop on the first tall pair and an unclear tip on the second. With pooling and one change, f. 84r line 5 also enters, but paired tall stems replace the raised mark over a low pair. The last two runs have 25 pooled occurrences in that order and 19 in reverse. This is strong evidence for reuse and weak evidence for any specific instruction.</p>
    <p>{link('ink.html#set4','Independent readings')} · {link('results/water/counts.tsv','Reversal check')} · {link('formula/README.md','Detailed formula comparison')}</p></section>
    <section id="star"><h2>What worked on new pages</h2>
    <div class="twos">{yshot(dict(scan='195',box='208,1990,644,2157',first='195036001',last='195036001'),16)}{yshot(dict(scan='10',box='580,330,1030,560',first='10001001',last='10001001'),16)}</div>
    <p>A long-armed form opens many entries next to a star. It also opens plant descriptions. The preselected prediction was at least three times the rate at ordinary line starts. The actual reserve ratio was <b>7.8 times</b>. The first line on each scan was counted separately. Marginal stars were identified from existing location annotations.</p>
    {tab('Selection|Star starts|Other starts|Three-position prefix by star|Longer prefix by star',[['Initial','44 / 160','9 / 389','11 / 160','3 / 160'],['Reserve','36 / 142','12 / 370','11 / 142','0 / 142']])}
    {signs('G7b G87 G54')}
    <p>The shorter prefix also passed its test on six reserved scans. Ten selected starts and controls were checked twice. Readers agreed on seven long arms, one short arm and two paired stems. At two sites the star could indicate the preceding line. On the initial herbal scans the same long-armed form starts 17 of 114 top lines against nine of 1,402 later lines. An opening convention is a better reading than a translation of the sign as “take”.</p>
    <p>{link('tests.html#TK','Prediction')} · {link('ink.html#set1','Ten checks')} · {link('results/stars.tsv','Breakdown')} · {link('results/measurement.txt','Within-page comparison')}</p></section>'''
    historical=f'''<section id="historical"><h2>Independent witnesses or the same story twice?</h2>
    <div class="twos">{hfig('sloane4016',153)}{hfig('canon408',143)}</div>
    <p>These two entries link <i>Pristereon</i> to vervain and mention two kinds. Two basal pairs of broader leaves give way to narrower divisions and three tufted heads, the middle one higher. Treat the testimony as one tradition. The shared henbane passages in {ref('sloane4016',101)} and {ref('canon408',121)} even repeat “horse’s tooth” within the synonym list. Two stray names in Canon reappear at {ref('canon408',123)}. There is no demonstrated matching error in Yale.</p>
    <div class="twos">{hfig('canon408',20)}{hfig('ljs46',51)}</div>
    <p>Five similar pictures on Canon views 18, 19, 20, 21 and 23 correspond to LJS 46 views 68, 102, 51, 86 and 57. Above, six red-edged oval leaves and five round tips survive together. None of the four transitions survives. A search for the best ordered triplets against Yale did no better than 177 of 499 shuffles for large plants and 387 for small drawings. The image screen compared all 2,854 × 372 combinations. Humans surveyed every shelf page and examined selected pairs closely. These were not a million human judgments.</p>
    <p>{link('transmission/README.md','Historical collation')} · {link('matrix/README.md','All 1,061,688 visual comparisons')} · {link('matrix/anchors.jpg','Three priority plant comparisons')} · {link('matrix/SOURCES.md','Picture key')}</p>
    <h3>Black henbane and deadly nightshade</h3>
    <div class="three">{yfig('H072')}{hfig('canon408',121)}{yfig('H001')}</div>
    <p>Henbane in Canon carries repeated green cups along lateral branches. The three dark heads on f. 37v have no such rows of cups. For f. 1v the isolated dark cap over a pale cup does not identify a species. “Strignos” in {ref('bodl130',44)} and “Solatrum” in {ref('ljs236',439)} give historical terms, without fixing deadly nightshade. Seed colours in {ref('cpp_10a_159',64)} distinguish kinds of henbane, but pepper also has three kinds.</p>
    <p>In {ref('cpp_10a_159',63)} and the following chapter the two plants share a cold quality and crushed leaves with meal. Only one five-position pattern is common to the opening four lines of both proposed Yale plants. It occurs on 196 scans. On whole pages, 3,015 of 7,749 control pairs match as well or better for two ordered similarities. The proposed colour modifiers failed to transfer. {link('seeds/README.md','Seed and preparation tests')}.</p>
    <h3>What a secure link between words and a picture looks like</h3>
    <div class="twos">{hfig('ljs62',18)}{hfig('ljs62',28)}</div>
    <p>Two snakes put their mouths against a root in the Moon herb illustration. The Greek passage actually describes two snakes sucking the root. This is a more discriminating link than a Moon beside an herb. No matching repeated Voynich label gives us that combination. The five numbered historical plant names in {ref('canon408',23,'Canon views 23–27')} recur in order in the margins of {ref('canon408',166)}. Four of 19 new Yale label pairs recurred in order, yet all four also recurred in reverse. Only one pair survived both boundary methods. {link('order/README.md','Direction and length controls')}.</p>
    <h3>Tests of recipes and quantities</h3>
    <div class="three">{hfig('ljs419',5,1)}{hfig('ljs419',52,1)}{hfig('ljs419',163,1)}</div>
    <p>Three versions give a powder to drink, a half <i>ottava</i> and a male or female recipient. The interval changes, and warm wine can intervene. Tests sought stable groups on each side of a variable passage. Of 44,235 initial plant frames, zero returned among 32,545 reserved frames. One position of latitude gave nine against a shuffled average of 7.08. The comparison had little power to exclude a less literal formula. {link('formula/README.md','Frame test')}.</p>
    <p>In {ref('ljs236',95)} and {ref('cpp_10a_131',169)}, fever can distinguish water from wine. None of 20 repeated four-part assignments returned in 29 eligible reserve scans. A coriander schedule in {ref('ljs236',88)} and {ref('cpp_10a_131',34)} suggests repeated amounts. An unframed 2, 2, 3, 3 count occurs on both faces of f. 113. No supporting formula identifies the marks as numbers. {link('fever/README.md','Liquids and negation')} · {link('dose/README.md','Quantities')}.</p>
    <h3>Fertility, bathing and the Moon</h3>
    <div class="twos">{hfig('ljs236',375,1)}{hfig('ljs236',245,1)}</div>
    <p>The remedy on view 375 tells a woman considered sterile to bathe, dry herself, anoint the region of the womb and lie with her husband. It promises immediate conception. The same oil appears in other treatments, including wounds. {ref('ljs220',257)} aims to bring on the “flowers”, while {ref('ljs220',267)} treats excessive flow. A bath or a woman alone therefore cannot specify an indication. The schedule for a fourth and seventh day in {ref('cpp_10a_135',12)} failed to predict the next reference or action across 17 eligible comparisons. {link('timing/README.md','Timing study')}.</p>
    <div class="twos">{hfig('ljs463',51,1)}{hfig('ljs463',52,1)}</div>
    <p>The Virgo passages in LJS 463 and LJS 236 prefer a widow to a maiden under this Moon and predict few or no children for the latter. They sit among advice extending to sowing or schooling. The Yale Virgo ring gives no exact repeated frame for this warning. In a separate comparison the Scorpio and Sagittarius advice failed a Cancer check. The proposal that equal terms under the scales meant twelve hours also failed at the ram. Five to six of seven reserved signs have thirty figures, consistent with several ways to divide a cycle. These findings do not distinguish conception dating from general medical astrology.</p>
    <p>{link('ratings/README.md','Paired forecasts and Virgo')} · {link('hours/README.md','Days, hours and counts')} · {ref('ljs449',24,'Historical calendar wheel')} · {link('tests.html#MO','Zodiac readings')}</p></section>'''
    files=[('README.md','Scope and reproduction'),('coverage.tsv','All observations'),('evidence.tsv','Passages and translations'),('results/assessment.tsv','27 proposed readings'),('results/recount.txt','Independent label count'),('results/replay.txt','Search replay'),('results/inputs.sha256','Scored inputs'),('results/counts.tsv','Counts'),('results/positions.tsv','Each wildcard slot'),('results/placements.tsv','Caption placements'),('results/plant-summary.tsv','Each label'),('results/plant-hits.tsv.gz','All label hits'),('results/locations.tsv.gz','All query hits'),('results/post/locations.tsv.gz','Long and short label checks'),('results/water/locations.tsv.gz','Nineteen-position search'),('results/sensitivity/alternatives.tsv','Proposed alternatives'),('results/sensitivity/locations.tsv.gz','Alternative hits'),('matrix/scores.tsv.gz','Visual similarities'),('../manuscript-shelf/views.tsv','View index'),('../manuscript-shelf/sources.tsv','Source history'),('../dictionary/10-review/corpus/sources.csv','Yale photographs')]
    end=f'''<section id="find"><h2>Search the register</h2>
    <p>Search across observations, historical passages, working English translations, proposed tests and picture identifiers. Try “vervain”, “wine fever”, “Virgo”, “F120” or “womb”. Entries are excerpts, not complete editions.</p>
    <div class="line"><label for="keyword">Find</label><input id="keyword" type="search" placeholder="Word, image ID or shelfmark"><select id="scope" aria-label="Record type"><option value="">All records</option><option value="evidence">Detailed evidence</option><option value="close">Close observations</option><option value="survey">Survey observations</option></select></div>
    <p id="result" aria-live="polite"></p><div id="hits"></div></section>
    <section id="books"><h2>Coverage of the fifteen collections</h2>
    <p>Seventeen independent readers divided the shelf. All 2,854 views have one observation, including covers and blanks. Readers revisited 820 views closely. The other 2,034 were surveyed in numbered contact sheets. The 779 records on 532 views include 19 separate collation notes. Fourteen are visual only. Repeated readings of the same view are retained separately.</p>
    {pairs}</section>
    <section id="data"><h2>Evidence and methods</h2>
    <p>Photographs come from the fifteen local collections and ordinary Yale colour scans. The full tests use the shared visual book with G13 expanded and joined locations counted once. No dictionary or reading decision has been changed. The 34 reserved scans were withheld for this text study. The reading book was regenerated between the initial input log and final selection. A replay on the verified scoring version reproduced every query location. The long label, canister restoration and nineteen-position comparisons were checked after release. See the {link('tests.html','predictions and limitations')}.</p>
    <div>{''.join(short(title,path) for path,title in files)}</div></section>
    <script src="find.js"></script><script src="filter.js"></script>'''
    save('index.html','Manuscript comparisons',intro+herbal+jar+water+historical+end)
if __name__=='__main__':
    for b in books:readerpage(b)
    searchdata();photos();inkpage();vesselpage();testpage();labelpage();home()
