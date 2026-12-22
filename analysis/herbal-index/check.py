"""Verify the offline exports, provenance, image coverage and reverse lookups."""
from collections import Counter,defaultdict
from urllib.parse import unquote
from functools import lru_cache
import csv,json,re
from PIL import Image
from sources import ROOT,HERE,read,manuscripts,voynich
from archive import records,checksum
from match import make_links
import shelf

@lru_cache(None)
def lines(path):
    with path.open('rb') as f:return sum(1 for _ in f)

def local(target):
    path,_,frag=target.partition('#')
    path=ROOT/path
    assert path.is_file(),path
    if re.fullmatch('L[0-9]+',frag):
        assert 1<=int(frag[1:])<=lines(path),target

def verify_views(row):
    if not row['image']:
        assert row['status']=='missing'
        return
    with Image.open(ROOT/row['image']) as original:
        w,h=original.size
    if row['box']:
        l,t,r,b=map(int,row['box'].split(','))
        assert 0<=l<r<=w and 0<=t<b<=h,row['id']
        w,h=r-l,b-t
    for where,mw,mh in [('views',1120,1390),('thumbs',216,244)]:
        with Image.open(HERE/where/(row['id']+'.jpg')) as view:
            view.load()
            assert view.width<=mw and view.height<=mh
            assert abs(view.width*h-view.height*w)<=1.1*max(w,h),row['id']

def check_markdown():
    for path in HERE.rglob('*.md'):
        for link in re.findall(r'\]\(([^ )]+)',path.read_text()):
            if link.startswith(('https:', 'http:', '#')):continue
            base=unquote(link.split('#')[0])
            assert (path.parent/base).exists(),(path,link)

def main():
    js=(HERE/'herbals.js').read_text()
    assert js.startswith('const herbals=') and js.endswith(';\n')
    db=json.loads(js[len('const herbals='):-2])
    c=db['counts']
    assert c==json.loads((HERE/'counts.json').read_text())
    shelf.refresh(check=True)
    assert db['shelf']==read(shelf.COVER)
    assert db['locations']==read(shelf.LOCATIONS)
    refs=manuscripts()
    locations={r['id']:r for r in db['locations']}
    assert len(locations)==len(db['locations'])
    shelf_books={r['book']:r for r in db['shelf']}
    assert {r['id'] for r in refs if r['book'] in shelf_books}==set(locations)
    for r in refs:
        if r['id'] in locations:
            row=locations[r['id']]
            assert shelf_books[r['book']]['shelf']==row['shelf']
            local(row['record'])
            local(row['register'])
            if r['input'].startswith('analysis/herbal-index/inputs/shelf.tsv#'):
                assert all(row[k]==r[k] for k in ('label','image','box','register'))
    assert sum(int(r['pictures']) for r in db['shelf'])==len(locations)
    assert len({r['book'] for r in refs})==c['books']
    voy,atlas=voynich()
    assert refs==read(HERE/'plants.tsv')==db['plants']
    assert voy==read(HERE/'voynich.tsv')==db['voy']
    assert list(records(refs))==read(HERE/'sources.tsv')
    assert db['keys']==read(HERE/'names/keys.tsv')
    assert [n for n in db['names'] if n['source']=='Historical atlas']==atlas
    assert [n for n in db['names'] if n['author']!='Project']==read(HERE/'proposals/proposals.tsv')
    assert read(HERE/'choices.tsv')==[{k:n.get(k,'') for k in atlas[0]} for n in db['names']]
    locs={v['id'] for v in voy}
    rbook={r['id']:r['book'] for r in refs}
    for v in voy:
        assert checksum(v['image'])==v['sha256']
    for p in db['names']+db['keys']: local(p['local'])
    for s in db['studies'].values(): local(s['source'])
    for n in db['names']:
        ids=set(n['targets'].split('|'))-{''}
        assert ids<=locs and n['scope']==('unplaced' if not ids else 'exact' if len(ids)==1 else 'folio'),n
    for path in {r['input'].split('#')[0] for r in refs}:local(path.replace('.tsv','/README.md'))
    imaged=Counter(r['book'] for r in refs if r['image'])
    assert len(refs)==c['entries'] and sum(imaged.values())==c['images']
    assert c['pictures_compared']==len(voy)*c['images']
    assert len(db['books'])==c['books']==len(set(rbook.values()))
    assert len({(r['image'],r['box']) for r in refs if r['image']})==c['images']
    print('Verified archival digests, source tables and placements.',flush=True)
    links=make_links(voy,shelf.matching_rows(refs,db['locations']),db['names'],db['keys'])
    assert len(links)==c['name_pairs']
    seen=set()
    forward=defaultdict(set)
    reverse=defaultdict(set)
    coverage=Counter()
    reviews={(r['voynich'],rid):r['anchor'] for f in ('observations','reviewed')
             for r in read(HERE/(f+'.tsv')) for rid in r['references'].split()}
    with (HERE/'cross-reference.tsv').open(newline='') as f:
        rows=csv.reader(f,delimiter='\t')
        next(rows)
        for v,r,x,y,anchor,reasons in db['pairs']:
            assert v in locs and r in rbook and (v,r) not in seen
            seen.add((v,r))
            if x:
                assert 1<=x<=c['images'] and x not in forward[v]
                forward[v].add(x)
                coverage[v,rbook[r]]+=1
            if y:
                assert 1<=y<=5 and y not in reverse[r]
                reverse[r].add(y)
            assert anchor==reviews.pop((v,r),'')
            assert reasons==[list(a) for a in links.pop((v,r),[])]
            for reason in reasons or [['']*5]:
                assert next(rows)==[v,r,str(x or ''),str(y or ''),anchor,*reason]
        assert next(rows,None) is None
    assert not reviews and not links and len(seen)==c['retained']
    for v in locs:
        assert set(range(1,16))<=forward[v]
        for book,n in imaged.items():assert coverage[v,book]>=min(6,n)
    for r in refs:assert len(reverse[r['id']])==(5 if r['image'] else 0)
    drawings=read(HERE/'drawings.tsv')
    assert {r['id'] for r in drawings}==locs
    assert len({r['working_name'] for r in drawings if r['working_name']})==c['tests']
    assert sum(int(r['linked_entries']) for r in drawings)==c['name_pairs']
    print('Verified',len(seen),'pairs and both directions of visual ranks.',flush=True)
    for row in refs+voy:verify_views(row)
    print('Verified',2*(c['images']+len(voy)),'offline JPEGs.',flush=True)
    check_markdown()
    print('Verified local Markdown links.')

if __name__=='__main__':main()
