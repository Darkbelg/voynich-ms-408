"""Audit the fixed comparison and its offline destinations without touching the live gallery."""
from report import *
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib
def filehash(f):
    with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
raw=read(frozen+'comparisons.tsv')
assert len(raw)==28 and len({d['plant'] for d in raw})==24
for d in raw:
    i=int(d['drawing'])
    assert pairs[i]['path']==d['link'].split('#')[1]
    assert d['judgment']=='Keep for review'
    for k,b in [('drawing','box'),('plant','plant_box')]:
        assert atlas['entries'][d[k]]['box']==list(map(int,d[b].split(',')))
assert len(notes)==28 and len({(t['n'],blocks[i][0]) for i,t in pairs.items()})==17
assert (len(pages),len(herb),len({p[0] for p in pages}))==(129,134,126)
assert len([i for i in pairs if main(i)])==12 and sum(full(i) for i in pairs)==16
assert [i for i in pairs if full(i) and any(w.seq==captions[i][0].seq and ok(w) for w in large[target(i)])]==[84,175]
assert not any(r['firm'] for r in tests if r['primary']=='1')
assert len([r for r in read('repeated.tsv') if r['same']=='1'])==4
assert [(r['scan'],r['segment']) for r in read('windows.tsv')]==[('36','9'),('180','34')]
assert len(read('echoes.tsv'))==19 and set(cups)==set(heads)==set(range(1,20))
assert {j for j in cups if '?' in cups[j]}=={11,12,18}
for test,expected in [('literal',['f18v']),('pooled',['f18v','f21v'])]:
    assert [r['page'] for r in read('pair-check.tsv') if r['test']==test and r['drawing']=='212' and r['distinct']=='2']==expected
assert len(read('scores.tsv'))==2*28*129
for test,total in [('firm',27),('loose',152)]:
    rows=[r for r in shared if r['test']==test]
    assert len(rows)==total
    for r in rows:
        a=int(r['drawing'])
        for field,subset in [('from_runs',adjacent(a)),('to_runs',large[target(a)])]:
            for rid in r[field].split():
                w=runs[int(rid)]
                assert w in subset and groups(w)==r['seq'] and ok(w) and (test!='firm' or w.strict)
    assert total==sum(int(ranks[i,test]['common']) for i in pairs)
for name in ['firm','loose']:
    rows=[r for r in read('scores.tsv') if r['test']==name]
    for i in pairs:
        s=[r for r in rows if int(r['drawing'])==i]
        chosen=next(float(r['score']) for r in s if r['saved']=='1')
        assert len(s)==129 and int(ranks[i,name]['first'])==1+sum(float(r['score'])>chosen for r in s)
for p,n,k,a in [('root',31,27,19),('leaf',36,31,12)]:
    q=[r['seq'].split() for r in read('controls.tsv') if r['part']==p]
    assert len(q)==n and sum('G87' in s for s in q)==k and sum(s[0]=='G87' for s in q)==a
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        for k in ('href','src'):
            if k in attrs:self.links.append(attrs[k])
        if 'id' in attrs:
            assert attrs['id'] not in self.ids
            self.ids.add(attrs['id'])
        if tag=='img':assert attrs['alt'] and int(attrs['width'])>0 and int(attrs['height'])>0
page=Page()
page.feed(Path('index.html').read_text())
assert Path('index.html').read_text()==report()
assert all('d'+str(i) in page.ids for i in pairs)
inks={}
def validate(href,base):
    url=urlsplit(href)
    if url.scheme:return
    loc=base/unquote(url.path)
    if url.path and url.path!='checks.sha256': assert loc.exists(),(base,href)
    if not url.path and url.fragment:assert url.fragment in page.ids
    if url.path.endswith('parallel/index.html') and '/' in url.fragment:
        n,part,ink=map(int,url.fragment.split('/'))
        if n not in inks:
            raw=Path(f'../../parallel/data/{n:03}.js').read_text()
            inks[n]={int(a[0]) for a in json.loads(raw.split(',',1)[1].split(');')[0])}
        assert ink in inks[n],(n,ink)
for href in page.links:validate(href,Path('.'))
for f in [*Path('.').glob('*.md'),*Path('readers').glob('*.md')]:
    for href in re.findall(r'\]\(([^)]+)\)',f.read_text()):validate(href,f.parent)
for r in photos.values():
    with Image.open(r['crop']) as im:
        assert im.size==(int(r['right'])-int(r['x']),int(r['bottom'])-int(r['y']))
        im.verify()
assert len(photos)==len(list(Path('ink').glob('*.png')))
for r in read('reading-inputs.tsv')+read('additional-inputs.tsv'):
    assert filehash(r['file'])==r['sha256'],r['file']
for r in read('sources.tsv'):
    assert filehash(r['file'])==r['sha256'],r['file']
print(f'Verified 28 drawings, 129 botanical panels, {len(photos)} crops, {len(page.links)} links and images, ink IDs on {len(inks)} scans and 203 ordinary-colour source hashes.')

