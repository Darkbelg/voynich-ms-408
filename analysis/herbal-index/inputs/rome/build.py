"""Rebuild from the repository root."""
from pathlib import Path
from PIL import Image
import csv, subprocess, collections
root = Path('analysis/herbal-index/inputs/rome')
src = Path('analysis/recipe-parallels/simples')
register = src / 'sources.tsv'
url = register.read_text().splitlines()[19].split('\t')[1]
pdf = src / 'originals/rome.pdf'
fields = 'id book title date location status label common taxon image box original url register note'.split()
def pictures():
    result = {}
    for row in (root/'readings.txt').read_text().splitlines():
        p,*tokens = row.split()
        assert int(p)==len(result)+1
        for token in tokens:
            p = len(result)+1
            boxes = result[p] = []
            for item in token.split(','):
                if item=='-':continue
                kind = 'group' if item.startswith('g') else 'uncertain' if item.startswith('?') else 'unnamed'
                item = item.lstrip('g?')
                side = item[0].upper() if item[0] in 'lr' else 'M'
                a = list(map(int,item.lstrip('lr').split(':')))
                if len(a)==1:a.insert(0,0)
                if len(a)==2:a = [46 if side=='R' else 0,a[0],56 if side=='L' else 100,a[1]]
                boxes.append([side,kind,a])
            counts=collections.Counter(b[0] for b in boxes)
            used=collections.Counter()
            for b in boxes:
                used[b[0]]+=1
                if counts[b[0]]>1:b[0]+=str(used[b[0]])
    assert len(result)==593
    return result
def run():
    (root/'pages').mkdir(exist_ok=True)
    if len(list((root/'pages').glob('r-*.jpg')))!=593:
        subprocess.run(['pdfimages','-j',str(pdf),str(root/'pages/r')],check=True)
    names={}
    for path in sorted(root.glob('names-*.tsv')):
        for row in csv.DictReader(path.open(),delimiter='\t'):
            key=(int(row['page']),row['column'])
            assert key not in names, key
            names[key]=row['name'],row['notes']
    for p,first,others in [(22,'M',['L','R']),(203,'L1',['L2']),(203,'R1',['R2','R3']),
                           (505,'M1',['M2']),(535,'M1',['M2','M3','M4','M5'])]:
        name,note=names[p,first]
        for position in [first]+others:
            names[p,position]=(name,('Shared entry for several pictures. '+note).strip())
    rows=[]
    named=[]
    audit=[]
    for p,boxes in pictures().items():
        image=root/'pages'/f'r-{p-1:03}.jpg'
        with Image.open(image) as im:
            w,h=im.size
        status='No independent plant picture seen'
        if p in [1,592,593]:status='Binding'
        if boxes:status=' '.join(b[0] for b in boxes)
        audit.append([p,image,len(boxes),status])
        for col,kind,a in boxes:
            unit=min(w/100,h/150)
            x,y,X,Y = [round(v*unit) for v in a]
            if a[2]==100:X=w
            if a[3]==150:Y=h
            assert 0<=x<X<=w and 0<=y<Y<=h
            key = p,col
            name,note=names.pop(key,('',''))
            if name:
                if kind=='unnamed':kind='named'
                named.append(key)
            if kind=='group':note='Plant group in one composition. '+note
            if kind=='uncertain':note='Uncertain as an independent plant illustration. '+note
            if name:note='Latin entry associated by position. '+note
            anchor=f'#page={p}'
            loc=dict(M='main',R='right',L='left')[col[0]]+(' '+col[1:] if len(col)>1 else '')
            row=[f'rome-{p:03}-{col.lower()}','rome','Rome, Biblioteca Casanatense MS 459','Late 14th century',f'PDF p. {p}, {loc}',kind,name,'','',image,f'{x},{y},{X},{Y}',str(pdf)+anchor,url+anchor,str(register)+'#L20',note.strip()]
            assert len(row)==len(fields)
            rows.append(row)
    for path,data in [(root.parent/'rome.tsv',[fields]+rows),(root/'coverage.tsv',[['page','image','count','positions_or_exclusion']]+audit)]:
        with path.open('w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(data)
    print(len(rows),'pictures',len(named),'labels',sum(bool(a[2]) for a in audit),'included pages')
    assert not names, names
if __name__=='__main__':run()
