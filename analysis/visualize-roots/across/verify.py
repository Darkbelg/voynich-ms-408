"""Check the frozen study and its links without opening a browser or changing a review."""
from pathlib import Path
import csv,os,hashlib,re,json
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from PIL import Image
os.chdir(Path(__file__).resolve().parent)
def read(f,sep='\t'):
    with open(f) as stream:return list(csv.DictReader(stream,delimiter=sep))
def sha(f):
    with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
original='originals/root-comparisons.tsv'
assert sha(original)=='5b81df41957da011198b39961008a86ec77445e26c12c342204b29c14d91feb4'
assert json.loads(Path('originals/export.json').read_text())=={r['link'].split('#')[1]:dict(state=r['judgment'],note=r['note']) for r in read(original)}
pairs=read('pairs.tsv')
assert len(pairs)==11 and len(set(r['plant'] for r in pairs))==10
assert len(list(Path('earlier').glob('*.jpg')))==66
assert len(list(Path('panels').glob('*.jpg')))==17
for img in Path('.').rglob('*.jpg'):
    with Image.open(img) as im:im.verify()
q=read('queries.tsv');loc=read('locations.tsv')
assert sum(t['test']=='primary' for t in q)==7
assert all(t['on_scan']=='0' and t['on_picture']=='0' for t in q)
for t in q:
    hits=[r for r in loc if all(t[k]==r[k] for k in ('drawing','test','target')) and r['source']=='0']
    assert len(hits)==int(t['other']) and sum(int(h['firm']) for h in hits)==int(t['firm'])
    assert all(r['seq']==t['query'] for r in hits)
assert not read('across-gaps.tsv') and not read('one-unknown.tsv')
assert len(set(t['seq'] for t in read('shared-pages.tsv')))==9
assert min(int(t['occurrences']) for t in read('shared-pages.tsv'))==59
assert [(r['other'],r['firm'],r['sky'],r['zodiac']) for r in q if r['test']=='primary' and r['drawing']=='234']==[('77','40','16','17')]
assert {r['test']:r['other'] for r in q if r['drawing']=='234' and r['target']=='H125'}=={'primary':'77','tailed':'4','foot':'26','tailed foot':'0','omit initial':'27'}
for part,n,m in [('root',31,27),('leaf',36,31)]:
    group=[r for r in read('controls.tsv') if r['main']==part]
    assert len(group)==n and sum('G87' in r['seq'].split() for r in group)==m
assert set.intersection(*(set(r['seq'].split()) for r in read('controls.tsv') if r['chosen']=='root'))=={'G87'}
src={r['order']:r for r in read('../../grounding/sources.tsv')}
sourcefiles=set()
for c in read('crops.tsv'):
    r=src[c['scan']]
    assert '../'+r['file']==c['source'] and r['yale_original_url']==c['url']
    assert 0<=int(c['left'])<int(c['right'])<=int(r['width'])
    assert 0<=int(c['top'])<int(c['bottom'])<=int(r['height'])
    assert Path(c['file']).exists()
    sourcefiles.add(c['scan'])
sourcefiles.update(r['scan'] for r in read('../../root-to-page/inventory.csv',',') if re.fullmatch('[XY][0-9]{3}',r['code']))
for n in sourcefiles:
    r=src[n]
    assert sha('../'+r['file'])==r['sha256']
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
        if tag=='img':assert 'alt' in attrs
page=Page()
page.feed(Path('index.html').read_text())
assert all('d'+r['drawing'] in page.ids for r in pairs)
inks={}
def validate(href,base):
    url=urlsplit(href)
    if url.scheme:return
    loc=base/unquote(url.path)
    if url.path and url.path!='checks.sha256': assert loc.is_file(),(base,href)
    if not url.path and url.fragment:assert url.fragment in page.ids
    if url.path.endswith('parallel/index.html') and '/' in url.fragment:
        n,part,ink=map(int,url.fragment.split('/'))
        if n not in inks:
            raw=Path(f'../../parallel/data/{n:03}.js').read_text()
            inks[n]={int(a[0]) for a in json.loads(raw.split(',',1)[1].split(');')[0])}
        assert ink in inks[n],(n,ink)
for href in page.links:validate(href,Path('.'))
for f in [Path('README.md'),*Path('records').glob('*.md')]:
    for href in re.findall(r'\]\(([^)]+)\)',f.read_text()):validate(href,f.parent)
print(f'Verified 11 comparisons, {len(q)} queries, {len(sourcefiles)} source scans, {len(page.links)} links and images, and ink destinations on {len(inks)} scans.')
