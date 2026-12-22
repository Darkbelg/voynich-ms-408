"""Combine independent observations without merging or silently adjudicating them."""
from corpus import *
from PIL import Image
from functools import lru_cache
S=A/'manuscript-shelf'
Y={int(r['order']):r for r in read(A.parent/'index.csv',',')}
books={r['id']:r for r in read(D/'inputs/catalogue.tsv')}
views={(r['id'],r['view']):r for r in read(D/'inputs/views.tsv')}
reader=D/'readers'
details=D/'details'
details.mkdir(exist_ok=True)
def gather():
    surveys={};ev=defaultdict(list)
    for f in sorted(reader.glob('*-views.tsv')):
        for v in read(f):
            k=v['book'],v['view']
            assert k not in surveys and v['observation'].strip()
            surveys[k]=dict(reader=f.name.split('-')[0],**v)
    assert set(surveys)==set(views) and len(views)==2854 and len(books)==15
    for f in [*sorted(reader.glob('*-evidence.tsv')),D/'transmission/collation.tsv']:
        for i,v in enumerate(read(f),2):
            k=v['book'],v['view']
            assert k in surveys
            key=f"{k[0]}-{int(k[1]):03}-{len(ev[k])+1}"
            ev[k].append(dict(ref=key,observer=f.stem.split('-')[0],file=f.relative_to(D).as_posix(),row=i,**v,crop=f'details/{key}.jpg'))
    rows=[];items=[]
    for k,v in views.items():
        rows.append(dict(**surveys[k],entries=len(ev[k]),label=v['label'],local='../manuscript-shelf/'+v['image'],source=v['source_url'],sha256=v['image_sha256']))
        if not ev[k]:continue
        with Image.open(S/v['image']) as im:
            for x in ev[k]:
                items.append(x)
                for obj in x['yale'].split():
                    assert obj=='-' or obj in art or (obj.startswith('scan:') and int(obj[5:]) in Y),obj
                l,t,r,b=map(int,x['box'].split(','))
                assert 0<=l<r<=im.width and 0<=t<b<=im.height
                im.crop((l,t,r,b)).convert('RGB').save(D/x['crop'],quality=93,subsampling=0,optimize=True)
    table(D/'coverage.tsv',rows)
    table(D/'evidence.tsv',items)
    print(Counter(r['scale'] for r in rows),len([x for x in rows if x['entries']]),len(items))
if __name__=='__main__':gather()
