"""Checked source index and sign sheets for this study."""
import sys,csv,hashlib,html
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parents[1]
sys.path.insert(0,str(A/'shelf-study'))
from corpus import read, table, sha
# The letters and numbers on the left refer to files and line numbers of the prior transcriptions.
uses={
'a3':'insert juice | likewise | alternatively | if a worm enters the ear',
'a12':'ground and inserted | draws out menses',
'a13':'ground and inserted | menses draws out | insertion then other outcomes',
'a15':'if two, for two | if three, for three',
'a16':'restrains menses | menses restrains',
'a18':'if a woman does not want to conceive again | duration | will not conceive',
'a20':'take | of each | weights | honey | repeated use',
'a21':'give to drink | same outcome after shorter direction',
'a26':'give ground vervain to drink | expel the fetus | likewise',
'a28':'if fever with water | without fever with wine',
'b3':'root weights | wash | as thick as honey | if fever with water | without fever with wine',
'b4':'pound | extract juice | place on wound | will heal',
'b5':'against stone | seven days | another remedy | repeated stone',
'b6':'against fevers | leaves and roots | boil in water | morning | nine days',
'b8':'anoint | repeated oil | heat | repeated operations',
'b10':'against quartan fever | boil in wine | change quantity of cloves',
'b11':'against tertian fever | pound with vinegar and salt | likewise for the same',
'b12':'against continuous fever | mix together | ointment',
'b13':'against fevers | cannot sleep | anoint | will sleep',
'b14':'juice of four ingredients | two oils in list | add wax',
'b15':'boil in water | wash with same water | stains, a household use',
'b18':'make powder | with honey | take leaves | frequency',
'c6':'against womb pain | if a woman is sterile | bathe | anoint | expected outcome',
'c8':'against every fever | boil in wine | give to drink in morning',
'c9':'likewise against every fever | roots | boil in wine | give to drink | vomiting',
'c13':'take root of | wash | cook | eat | relief',
'c17':'if liquid sinks or floats | alternative prognoses',
'c22':'wash for head | another preparation | as much honey as suffices',
'c29':'take flowers | make powder | take root of',
'c39':'herbs in boiling water | covered seated patient',
'c44':'take roots | of each | cook in water | honey | morning | fifteen days'}
src=A/'manuscript-shelf'
views={x['view']:x for x in read(src/'views.tsv') if x['id']=='ljs236'}
def hist():
    for key,terms in uses.items():
        path='../../shelf-study/readers/thesaurus_'+key[0]+'-evidence.tsv'
        x=read(D/path)[int(key[1:])-2];v=views[x['view']]
        assert sha(src/v['image'])==v['image_sha256']
        yield dict(witness='UPenn LJS 236',view=x['view'],box=x['box'],topic=terms,original=x['original'],gloss=x['translation'],limits=x['alternative'],source=path+'#L'+key[1:],plate='../../manuscript-shelf/'+v['image'],local='../../manuscript-shelf/'+v['original'],original_url=v['source_url'])
table(D/'historical.tsv',hist())
glyph={x['code']:x['symbol'] for x in read(A/'parallel/groups.tsv')}
glyph.update({'G3a':glyph['G3']+'₁','G3b':glyph['G3']+'₂','G3u':glyph['G3']})
def form(ts):return ''.join(glyph.get(t) or '['+t+']' for t in ts)
events=read(D/'hits.tsv')
extra={140003008:'BD',194040008:'',}
photos={int(p.stem):p.name for p in D.glob('[0-9]*.png')}
details=['''<!doctype html><html lang="en"><meta charset="UTF-8"><title>MS 408 · Recurring expressions</title>
<link rel="stylesheet" href="../../font/forms.css"><style>
body{max-width:1150px;margin:2em auto;padding:0 1em;color:#352910;background:#faf9f5;font:18px/1.5 Georgia,serif}
a{color:#135969}img{display:block;width:100%;margin:1em 0;max-width:100%}article{border-top:1px solid #d5ccba;margin-top:1.75em}
.forms{font:clamp(23px,5vw,46px)/1.6 "MS 408 Forms";text-rendering:geometricPrecision;color:#251a0e}small{font:15px/1.5 system-ui;color:#5a554a}h2{font-size:23px}</style>
<h1>Recurring expressions</h1><p>Each image includes neighbouring writing. The type above it uses MS 408 Forms with comparison breaks. Follow the reading link for the book’s divisions. The G codes preserve a doubtful or unspecified shaft tip where the font shows the plain form. A bar with a raised mark already includes two low feet.</p>''']
marks={int(x['ink']):x for x in read(A/'dictionary/10-review/visual/symbols/current/locations.tsv') if x['ink'].isdigit()}
sources=read(A/'dictionary/10-review/corpus/sources.csv',',')
audit=[]
for key in sorted(photos):
    if key==194040008:
        ts=[marks[i]['code'] for i in range(key,key+21)]
        lab='Three groups at the opening'
        last=194040028;ends=[7,14,21]
    else:
        e=next(x for x in events if int(x['first'])==key and x['pattern'] in ('ABCD','BCD','BDC','BCC','BDD','XY','YX',extra.get(key)))
        last=int(e['last']);lab=e['pattern']
        ts=e['marks'].split()
        ends=[];k=0
        for c in lab:
            k+=dict(A=2,B=4,C=6,D=7,X=4,Y=3)[c];ends.append(k)
        assert k==len(ts)
        if key==140003008:
            for j in range(last+1,last+5):ts.append(marks[j]['code'])
            last+=4;ends.append(len(ts));lab+='E'
    m=[marks[i] for i in range(key,last+1)]
    assert ts==[x['variant'] or x['code'] for x in m]
    gaps=[int(q['box'].split()[0])-int(p['box'].split()[2]) for p,q in zip(m,m[1:])]
    boxes=[list(map(int,p['box'].split())) for p in m]
    box=','.join(str(op(v)) for op,v in zip([min,min,max,max],zip(*boxes)))
    s=int(m[0]['scan']); y=sources[s-1]
    assert y['order']==str(s) and sha(A.parent/y['file'])==y['sha256']
    f='../../../'+y['file'];o=y['yale_original_url']
    title=f"{m[0]['folio']} · scan {s} · ink {key}–{last} · {lab}"
    b=f'../../reading-book/index.html#{s}/{key}/0'
    glyphs=' '.join(form(ts[i:j]) for i,j in zip([0]+ends,ends))
    audit.append(dict(scan=s,folio=m[0]['folio'],pattern=lab,first=key,last=last,box=box,groups=' '.join(ts),box_gaps=' '.join(map(str,gaps)),photo=photos[key],local=f,original=o,book=b,sha256=y['sha256']))
    details.append(f'''<article id="i{key}"><h2>{title}</h2><a href="{b}">Reading book</a> · <a href="{f}">Colour scan</a> · <a href="{o}">Yale</a> · {box}<br><span class="forms">{glyphs}</span><br><small>{' '.join(ts)}</small><a href="{photos[key]}"><img loading="lazy" alt="Photographic detail of {title}" src="{photos[key]}"></a></article>''')
table(D/'inspection.tsv',audit)
(D/'plates.html').write_text('\n'.join(details)+'</html>')
