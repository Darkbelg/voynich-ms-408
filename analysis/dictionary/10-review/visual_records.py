"""Read the manually authored coverage notes. No image analysis or inferred entries."""
from pathlib import Path

def read_page(path,source):
    width,height=source['width'],source['height']
    page={'notes':[], 'rows':[], 'words':[]}
    entries={}
    scan=str(int(path.stem))
    word=None
    for number,raw in enumerate(path.read_text().splitlines(),1):
        if not raw.strip():
            continue
        if raw.startswith('#'):
            page['notes'].append(raw[1:].strip())
            continue
        where=f'{path.name}:{number}'
        fields,_,note=raw.partition('|')
        kind,*values=fields.split()
        record=dict(kind=kind,note=note.strip())
        if kind=='R':
            word=None
            y,z,x=map(int,values[:3])
            right=int(values[-1].rstrip('?'))
            gaps=[]
            edge=x
            for token in values[3:-1]:
                a,b=map(int,token.rstrip('?^').split('-'))
                if not edge<=a<b<=right:
                    raise ValueError(f'{where} gap {token} outside row or out of order')
                gaps.append([a,b,'?' in token,'^' in token])
                edge=b
            if not (0<=x<right<=width and 0<=min(y,z)<=max(y,z)<height):
                raise ValueError(f'{where} row outside page')
            record.update(y=[y,z],gaps=gaps,open=values[-1].endswith('?'),
                          area=[x,max(0,min(y,z)-65),right,min(height,max(y,z)+55)])
            page['rows'].append(record)
            continue
        x,y,a,b=area=list(map(int,values))
        if not (0<=x<a<=width and 0<=y<b<=height):
            raise ValueError(f'{where} rectangle outside page {area}')
        if kind=='A':
            word=None
            record.update(area=area)
            page['rows'].append(record)
            continue
        if kind=='W':
            word=f'manual-{path.stem}-W{len(page["words"])+1}'
            page['words'].append(word)
            key=word
            extra=dict(kind='Word',members=[])
        elif kind=='S' and word:
            l,t,r,d=entries[word]['area']
            if not (l<=x<a<=r and t<=y<b<=d):
                raise ValueError(f'{where} sign outside {word}')
            key=word+'-S'+str(1+len(entries[word]['members']))
            entries[word]['members'].append(key)
            extra=dict(kind='Sign',parent=word)
        else:
            raise ValueError(f'{where} unknown record or missing word')
        entries[key]=dict(scan=scan,area=area,crop=[x-55,y-55,a+55,b+55],
             caption=key.removeprefix('manual-'),observation=note.strip(),**extra)
    if not page['notes'] or any(not entries[k]['members'] for k in page['words']):
        raise ValueError(f'{path.name} missing observation or linked sign')
    return page,entries

if __name__=='__main__':
    import csv
    folder=Path(__file__).parent
    with open(folder.parents[2]/'index.csv') as f:
        scans={int(r['order']):dict(width=int(r['width']),height=int(r['height'])) for r in csv.DictReader(f)}
    counts=[0]*4
    for path in sorted((folder/'visual'/'coverage').glob('[0-9][0-9][0-9].txt')):
        try:
            page,entries=read_page(path,scans[int(path.stem)])
        except Exception as exc:
            print(path.name,exc)
            continue
        for i,k in enumerate('RAWS'):
            counts[i]+=sum(r['kind']==k for r in page['rows']) if i<2 else sum(e['kind'].startswith(k) for e in entries.values())
    print('Rows, context, words, signs',counts)
