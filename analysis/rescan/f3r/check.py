"""Recreate the f3r comparisons from the local project. No transcriptions are imported from EVA."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, hashlib, re
here=Path(__file__).resolve().parent
a=here.parents[1]
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')
def write(file,fields,data):
    with (here/file).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(data)
sources=[]
for path in sorted((here/'originals').rglob('*')):
    if not path.is_file():continue
    short=path.relative_to(here/'originals')
    if 'augustana' in path.parts:
        url='https://www.tha.de/~harsch/'+short.relative_to('augustana').as_posix()
        by='Konrad von Megenberg / Bibliotheca Augustana'
        version='Buch der Natur V.83, unnumbered web edition' if path.suffix=='.html' else 'stylesheet'
    else:
        url='https://www.clerus.org/bibliaclerusonline/it/'+path.name
        by='Hildegard of Bingen / Bibliotheca Clerus'
        version='Physica I.154, anchor w2, unnumbered web edition' if path.suffix=='.htm' else 'navigation or stylesheet'
    sources.append([path.relative_to(here),url,by,'2026-12-21',version,hashlib.sha256(path.read_bytes()).hexdigest()])
write('sources.tsv','path url creator retrieved version sha256',sources)
# Make the primary texts readable without the original sites' navigation or scripts.
from html import unescape,escape
kon=next((here/'originals').rglob('kon_5083.html')).read_text().split('<h3>')[1].split('</h3>')[0]
hil=(here/'originals/jxf.htm').read_text(encoding='latin1').split('<a Name=fj>')[1].split('<a Name=fk>')[0]
def prose(s):
    return escape(' '.join(unescape(re.sub('<[^>]*>','',s.replace('<br>',' '))).split()))
page="""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Two descriptions of vervain</title><style>body{background:#fbf9f2;color:#1a332e;margin:3rem auto;max-width:760px;padding:0 6vw;font:20px/1.53 Georgia,serif} small,a{color:#7b3828;font:15px/1.55 system-ui}h1,h2{font-weight:400}</style><a href="../index.html#f3r">Pictures and writing on f. 3r</a><h1>Two descriptions of vervain</h1><small>These excerpts preserve the wording of the archived web editions, including editorial additions. Layout and spacing have been simplified. The two authors may have included different plants under the name.</small>"""
for key,name,fragment,source,suffix in [('konrad','Konrad von Megenberg · Buch der Natur V.83',kon,'kon_5083.html',''),('hildegard','Hildegard of Bingen · Physica I.154',hil,'jxf.htm','#w2')]:
    p,url,*_=next(r for r in sources if r[0].name==source)
    page+=f'<h2 id="{key}">{name}</h2><p>{prose(fragment)}</p><a href="{p}{suffix}">Saved original</a> · <a href="{url}{suffix}">Source</a>'
(here/'descriptions.html').write_text(page+'<p><a href="sources.tsv">Source register</a></p>')
# Scan the existing visual index only for leads. Keep G13 and uncertain gaps as indexed.
atlas=a/'dictionary/10-review/visual/symbols/current'
runs=[r for r in read(atlas/'words.tsv') if r['symbols'] and int(r['segment'])<900]
def test(s):
    return len(s)>=4 and s[0] in '■△' and s[1] in '◆◉' and s[2:4]=='●▲'
starts=[r for r in runs if r['before']=='start' and test(r['symbols'])]
hits=[r for r in runs if test(r['symbols']) or r['word'] in ('700201','700801','702401','702402')]
write('runs.tsv','folio scan segment run before symbols after inks bounds',[[r[k] for k in ('folio','scan','segment','word','before','symbols','after','ink','box')] for r in hits])
for first in ('700101','701101','701501','702001'):
    s=next(r['symbols'] for r in runs if r['word']==first)
    print(first,s,'whole',[r['word'] for r in runs if r['symbols']==s][:18], 'prefix count',sum(r['symbols'].startswith(s) for r in runs))
print('starts on 7',[(r['word'],r['symbols']) for r in starts if r['scan']=='7'])
print('other herbal starts',[(r['word'],r['folio'],r['symbols']) for r in starts if 3<=int(r['scan'])<=120 and r['scan']!='7'][:26])
print('all other starts',len(starts)-sum(r['scan']=='7' for r in starts))
# Compare the second opening under two spacing assumptions.
b,cont=[next(r for r in runs if r['word']==w) for w in ('701101','701102')]
needle=b['symbols']+cont['symbols'][:3]
segments=defaultdict(list)
for r in runs:
    segments[(r['scan'],r['segment'])].append(r)
follow=[]
loose=[]
for piece in segments.values():
    line=''.join(r['symbols'] for r in piece)
    if needle in line:
        loose.append([piece[0]['folio'],piece[0]['word'],line.count(needle),' '.join(r['symbols'] for r in piece)])
    for r,s in zip(piece,piece[1:]):
        if r['symbols']==b['symbols']:
            follow.append((r['folio'],r['word'],r['ink'],r['after'],s['word'],s['ink'],s['symbols']))
write('continuations.tsv','folio first_run first_ink gap next_run next_ink next_outline',follow)
write('unspaced.tsv','folio segment_first_run occurrences segment_with_indexed_spaces',loose)
print(needle,'following',follow,'ignoring gaps',loose)
# A narrow test of the repetition in radicem X, radicem Y. No claim that
# the Latin word order, spaces or identities are preserved in MS 408.
double=[]
for piece in segments.values():
    if not 3<=int(piece[0]['scan'])<=120: continue
    for i in range(len(piece)-3):
        x,y,z,t=piece[i:i+4]
        if x['symbols']!=z['symbols'] or y['symbols']==t['symbols']:continue
        if any(c in x['symbols'] for c in '?[]'):continue
        double.append((x['folio'],x['scan'],x['segment'],x['word'],z['word'],
                       ' '.join(v['symbols'] for v in (x,y,z,t)),
                       ' '.join(v['after'] for v in (x,y,z)),x['ink'],z['ink']))
write('paired-terms.tsv','folio scan segment first third outlines gaps first_inks third_inks',double)
print('X A X B windows',len(double),'on 7',[r for r in double if r[1]=='7'])
# Retain the original shortlist. No transfer of names to the canister groups.
p=a/'recipe-parallels'
short=[r for r in read(a/'visualize-roots/top-five.tsv') if r['large']=='H004']
slots=list(read(p/'formulas/slots.tsv'))
variants=list(read(p/'formulas/variants.tsv'))
def slot(r):return 'V'+r['canister']+' '+r.get('variant','main')
write('shortlist.tsv','drawing folio feature rank score part_box main alternatives viewer',[
    [r['small'],r['folio'],r['part'],r['rank'],r['score'],r['small_px'],
     *[' | '.join(slot(z) for z in group if z['drawing']==r['small']) for group in (slots,variants)],
     '../../visualize-roots/'+r['link']] for r in short])
vocab=list(read(a/'recipe-reverse/coverage/vocabulary.tsv'))
lists=list(read(p/'test/lists.tsv'))
target={r['recipe'] for r in vocab if r['key']=='vervain'}
checks=[]
for r in lists:
    if r['id'] not in target:continue
    botanicals=[b for b in vocab if b['recipe']==r['id']]
    # Deliberately generous upper bound: even if vervain and henbane have a match,
    # what else cannot be matched anywhere among the 238 small drawings?
    missing=[b['term'] for b in botanicals if b['key'] not in {'vervain','henbane'} and int(b['loose_n'])==0]
    checks.append((r['id'],r['ingredients'],' + '.join(missing)))
print(len(lists),'lists,',len(checks),'vervain rows,',len(short),'picture candidates')
write('coverage.tsv','list materials still_missing_even_if_vervain_and_henbane_are_supplied',checks)
assert all(row[-1] for row in checks)
