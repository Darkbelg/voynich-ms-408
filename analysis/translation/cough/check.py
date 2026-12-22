"""The fixed score, exact within-line null and offline evidence should agree."""
import re,itertools,collections,json
from PIL import ImageFont
from search import c,ROOT,OUT
from edges import permutation
from html.parser import HTMLParser
class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lines=0
        self.sign=False
        self.forms=0
        self.font=ImageFont.truetype(str(ROOT/'analysis/font/MS408Forms.ttf'),42)
        self.accept={r['symbol'] for r in c.rows(ROOT/'analysis/parallel/groups.tsv')}|{'⚁'}
    def handle_starttag(self,tag,attrs):
        kw=dict(attrs)
        for key in ('href','src'):
            if kw.get(key) and not kw[key].startswith('https:'):
                assert (OUT/kw[key]).is_file(),kw[key]
        if tag=='article': self.lines+=1
        if tag=='span' and kw.get('class')=='ink': self.sign=True
    def handle_endtag(self,tag):
        if tag=='span': self.sign=False
    def handle_data(self,data):
        if self.sign:
            assert all(x in self.accept for x in data)
            assert self.font.getmask(data).getbbox()
            self.forms+=1
def main():
    parser=Check()
    parser.feed((OUT/'index.html').read_text())
    marks=set(r['first_ink'] for r in c.rows(OUT/'observations.tsv'))
    assert marks=={f.stem.split('-')[1] for f in (OUT/'photos').glob('*.png')}
    assert parser.lines==parser.forms==len(marks)
    links={r['yale_original_url'] for r in c.rows(OUT/'scans.tsv')}
    for f in OUT.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if 'collections.library.yale.edu' in link: assert link in links,link
            if not link.startswith('https:'): assert (OUT/link.split('#')[0]).is_file(),link
    for sample in ((0,1,1,2),(2,2,2,1),(4,1,0,1),(0,0,0,3)):
        raw=[k for k,n in enumerate(sample) for _ in range(n)]
        brute=collections.Counter()
        for order in itertools.permutations(raw):
            hits=sum(a in (1,3) and b in (2,3) for a,b in zip(order,order[1:]))
            brute[hits]+=1
        pmf=permutation(sample)
        assert abs(sum(pmf)-1)<1e-8
        assert all(abs(n/sum(brute.values())-pmf[k])<1e-8 for k,n in brute.items())
    tags={r['id']:r for r in c.rows(OUT/'candidates.tsv') if r['mode']=='strict'}
    dist=collections.defaultdict(set)
    for row in c.rows(OUT/'occurrences.tsv'):
        assert row['G']==tags[row['id']]['G']
        assert all(not x['tentative'] and x['strict']!='?' for x in json.loads(row['locations']))
        assert (ROOT/row['local']).is_file()
        if row['record'].startswith('H'):dist[row['id']].add(row['record'])
    assert all(len(dist[k])==int(v['documents']) for k,v in tags.items())
    controls=[r for r in c.rows(OUT/'controls.tsv') if r['target']=='H089']
    assert len(controls)==121 and sum(int(r['as_good']) for r in controls)==100
    assert sum(int(r['as_good']) for r in controls[:24])==20
    print(len(marks),'ink checks. All links, font runs, control scores, candidate counts and small exact permutation tests passed.')
if __name__=='__main__': main()
