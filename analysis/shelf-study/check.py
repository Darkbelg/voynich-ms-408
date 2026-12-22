"""Offline publication, evidence, position and study consistency tests."""
from register import *
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from subprocess import run
from PIL import ImageFont
import gzip
class Check(HTMLParser):
    def __init__(self,file):
        super().__init__()
        self.file=file
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if 'id' in a:
            assert a['id'] not in anchors[self.file],(self.file,a['id'])
            anchors[self.file].add(a['id'])
        for key in ['href','src']:
            if key not in a:continue
            u=urlsplit(a[key])
            if u.scheme=='https' and tag=='a':continue
            assert not u.scheme and not u.netloc and not u.path.startswith('/'),u
            target=(self.file.parent/unquote(u.path)).resolve() if u.path else self.file
            assert target.is_file(),(target,self.file,u)
            links.append((target,u.fragment))
            if tag=='img':photos.add(target)
anchors=defaultdict(set);photos=set();links=[]
def check_shelf():
    # Keep the original study log intact when reading the archived view register.
    inputs=(D/'results/inputs.sha256').read_text().splitlines()
    digest,=[line.split()[0] for line in inputs if line.endswith('  ../manuscript-shelf/views.tsv')]
    assert sha(D/'inputs/views.tsv')==digest
    current={(r['id'],r['view']):r for r in read(S/'views.tsv')}
    assert all(current[k]==v for k,v in views.items())
    print('Original shelf views verified',len(views))
def run_checks():
    check_shelf()
    run(['sha256sum','-c','--quiet','predictions/frozen.sha256'],cwd=D,check=True)
    inputs=(D/'results/inputs.sha256').read_text().replace('../manuscript-shelf/views.tsv','inputs/views.tsv')
    run(['sha256sum','-c','--quiet','-'],cwd=D,input=inputs,text=True,check=True)
    assert (A/'font/MS408Forms.ttf').is_file()
    data=json.loads(raw.read_text().split('=',1)[1].strip().rstrip(';'))
    rr=load(True)
    pos={(str(r.s),str(m[0]),str(m[3])) for r in rr for m in r.m}
    assert (len(data['pages']),len(set(r.s for r in rr)),len(rr),sum(len(r.m) for r in rr),sum(r.base.count('?') for r in rr))==(213,204,5635,176329,2803)
    for html in [*D.glob('*.html'),*(D/'pages').glob('*.html')]:
        parser=Check(html)
        parser.feed(html.read_text());parser.close()
    assert len(anchors)>=19
    for target,frag in links:
        if not frag:continue
        if target.is_relative_to(D):assert frag in anchors[target],(target,frag)
        if target==A/'reading-book/index.html':assert tuple(frag.split('/')) in pos,(target,frag)
        if target==A/'parallel/index.html':
            a=frag.split('/')
            assert int(a[0]) in Y
            if len(a)>1:assert (a[0],a[2],a[3] if len(a)==4 else '0') in pos,a
        if target.parent==S/'books':assert (target.stem,frag.split('/')[0]) in views
    for p in photos:
        with Image.open(p) as im:im.verify()
    print('Local links',len(links),'unique linked photos',len(photos))
    for f in D.rglob('*.md'):
        for u in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if u.strip().startswith(('http','#')) or ' ' in u.strip():continue
            p=f.parent/unquote(urlsplit(u.strip()).path)
            if not p.exists():print('Check markdown link',f.relative_to(D),u)
    search=json.loads((D/'find.js').read_text().split('=',1)[1].strip().rstrip(';'))
    assert len(search)==2854+779
    for url,*_ in search:
        p,k=url.split('#')
        assert k in anchors[D/p]
    v=read(D/'coverage.tsv');e=read(D/'evidence.tsv')
    assert len(v)==2854 and len(e)==779 and sum(x['scale']=='close' for x in v)==820
    assert len(set((x['book'],x['view']) for x in e))==532
    assert len(set(x['reader'] for x in v))==17
    assert set((x['book'],x['view']) for x in v)==set(views)
    assert sum(x['original']!='-' and x['translation']!='-' for x in e)==765
    for x in e:
        assert all(x[k] for k in ('box','alternative','observation','test','confidence'))
        k=x['book'],x['view']
        l,t,r,b=map(int,x['box'].split(','))
        with Image.open(D/x['crop']) as im:assert im.size==(r-l,b-t)
    for b,x in books.items():assert sum(r['book']==b for r in v)==int(x['views'])
    print('Verified',len(v),'reader observations,',len(e),'evidence records')
    R=D/'results'
    assessment=read(R/'assessment.tsv');assert len(assessment)==27
    assert len(read(R/'placements.tsv'))==237
    assert len(read(R/'pair-tests.tsv'))>=39
    for folder in [R,R/'water',R/'post',R/'sensitivity']:
        slots=read(folder/'positions.tsv')
        for x in read(folder/'counts.tsv'):
            if x['scope']!='continuous' or x['one_strict']=='-':continue
            selected=[s for s in slots if s['sample']==x['sample'] and s['id']==x['id']]
            assert sum(int(s['strict_extra']) for s in selected)==int(x['one_strict'])
            assert sum(int(s['base_extra']) for s in selected)==int(x['one_base'])
        with gzip.open(folder/'locations.tsv.gz','rt') as f:
            for x in csv.DictReader(f,delimiter='\t'):
                assert (x['scan'],x['first'],x['part']) in pos
    with gzip.open(D/'matrix/scores.tsv.gz','rt') as f:
        scores=csv.reader(f,delimiter='\t')
        assert set(next(scores)[1:])=={f'{b}-{n}' for b,n in views}
        seen=set()
        for row in scores:
            assert len(row)==2855
            seen.add(row[0])
        assert seen==set(art) and len(art)==372
    print('Positions, tests, slots and 1,061,688 visual comparisons verified')
if __name__=='__main__':run_checks()
