"""Write the local comparison list from indexed positions, without altering the book."""
from study import *
def main():
    sheets={r['order']:r for r in rows(A.parent/'index.csv',',')}
    runs=[dict(r,partition=p) for p in parts for r in d[p]]
    selected={r['word']:'exact' if r['kind']=='whole' else 'longer' for r in get('occurrences.tsv')}
    for r in get('related.tsv'):
        if r['word'] not in selected:
            selected[r['word']]={'':'short','●':'double','●●':'triple','◉':'marked'}[r['text'][3:-3]]
    for r in get('predicted-runs.tsv'):selected[r['word']]='with' if r['bar']=='1' else 'without'
    for k in ('3900504','9101112','15807401'):selected[k]='rare'
    examples=[19900406,19901605,20301909,20301910,14100303,14100304,19302107,19302108,14201007,14201008,14500203,14500210,18500104,18501202,19200509,19903407,19000506,19002107]
    locations=[]
    for r in runs:
        k=r['word']
        if k not in selected:continue
        n=r['scan']
        src=sheets[n]
        t=r['text']
        pos=next(i for i,s in enumerate(t) if s in forms)
        assert len(t)==len(r['ink'].split())==len(r['codes'].split()) and '?' not in t
        locations.append(dict(scan=int(n),folio='f'+src['yale_label'].split(' (')[0],row=r['row'],seg=r['segment'],id=int(k),
                file=src['file'],yale=src['yale_original_url'],text=t,at=pos,ink=r['ink'].split(),codes=r['codes'].split(),
                box=list(map(int,r['box'].split())),angle=int(r['rotation']),left=r['before'],right=r['after'],set=r['partition'],group=selected[k]))
    assert len(locations)==len(selected)
    locations.sort(key=lambda r:r['id'])
    assert set(examples)<={r['id'] for r in locations}
    print(len(locations),Counter(r['group'] for r in locations))
    (HERE/'sites.js').write_text('const picks='+json.dumps(examples)+', sites='+json.dumps(locations,ensure_ascii=False,separators=(',',':'))+';\n')
if __name__=='__main__':main()
