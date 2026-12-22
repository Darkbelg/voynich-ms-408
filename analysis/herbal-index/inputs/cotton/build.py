"""Rebuild from the repository root. Boxes are in tens of pixels."""
import csv
from pathlib import Path
from PIL import Image
root=Path('analysis/herbal-index/inputs/cotton')
src=Path('analysis/reproductive-tests/05-recipes')
reg=src/'sources.csv'
sources={r['path']:(i,r) for i,r in enumerate(csv.DictReader(reg.open()),2)}
boxes={int(n):parts for n,*parts in [s.split() for s in (root/'boxes').read_text().splitlines()]}
names={}
for line in (root/'names').read_text().splitlines():
    n,p,fields=line.split(' ',2)
    names[int(n)]=(p,*(fields+':::').split(':')[:4])
# Map the pictures in box order to the edition. The manuscript's last leaves
# differ in order from the 1864 printed chapters. On scan 90 the second box
# is the right column, following both articles at left.
articles=[None,None,*range(1,12),*range(13,70),71,70,*range(72,144),
          164,165,166,167,148,149,150,144,145,146,147,*range(154,164),
          174,175,176,177,183,184,171,172,173,168,169,170,178,179,180,
          181,182,151,152,153]
assert sorted(i for i in articles if i)==sorted(names)==[i for i in range(1,185) if i!=12]
assert len(articles)==sum(map(len,boxes.values()))
iterator=iter(articles)
with root.with_suffix('.tsv').open('w') as f, (root/'coverage.tsv').open('w') as g:
    w=csv.DictWriter(f,'id book title date location status label common taxon image box original url register note'.split(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    c=csv.writer(g,delimiter='\t',lineterminator='\n')
    c.writerow(['scan','folio','items','articles','screen'])
    for n in range(1,303):
        key=f'originals/vit/{n:03}.jpg'
        i,r=sources[key]
        folio=r['version_or_location'].split(' actual')[0].removeprefix('Cotton Vitellius C III ')
        path=src/key
        with Image.open(path) as im: W,H=im.size
        art=[]
        for j,s in enumerate(boxes.get(n,[]),1):
            l,t,x,b=[int(k)*10 for k in s.split(',')]
            if n!=46:
                l,t,x,b=l-15,t-15,x+15,b+15
            assert 0<=l<x<=W and 0<=t<b<=H
            pos=('upper' if (t+b)/2<350 else 'lower' if (t+b)/2>570 else 'middle')+(' left' if (l+x)/2<W/2 else ' right')
            idx=next(iterator)
            p,label,taxon,common,note=names.get(idx,('','','','',''))
            if p:
                note=f'Cockayne I, art. {idx}, p. {p} (PDF {int(p)+122}). Edition names and proposed identifications. {note}'.strip()
                art.append(str(idx))
            elif n==46:
                note='Sprig held beside the book in the introductory miniature.'
            else: note='Plant illustration. Article match left open.'
            w.writerow(dict(id=f'cotton-{n:03}-{j:02}',book='cotton',title='British Library, Cotton MS Vitellius C III',date='early 11th century',location=f'{folio}, {pos} (scan {n:03})',status='named' if label else 'unnamed',label=label,common=common,taxon=taxon,image=path,box=','.join(map(str,(l,t,x,b))),original=path,url=r['url'],register=f'{reg}#L{i}',note=note))
        reason='plant drawing' if n in boxes else 'outside illustrated herbal' if n<30 or n>179 else 'animal section or closing text' if n>=158 else 'no distinct plant drawing'
        c.writerow([f'{n:03}',folio,len(boxes.get(n,[])),','.join(art),reason])
