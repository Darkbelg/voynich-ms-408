"""Current visual book projected onto the original indexed runs. No outside transcription."""
from pathlib import Path
import collections,csv,json,sys,re
HERE=Path(__file__).resolve().parent
A=HERE.parent
sys.path.insert(0,str(A/'symbol-patterns'))
from prepare import project,split,words,rows
from stars import mapdata
def save(p,items):
    items=list(items)
    with (HERE/p).open('w') as f:
        writer=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
def get(f):return list(rows(HERE/f))
def region(n):
    return next(s for lim,s in [(113,'early'),(120,'transition'),(134,'wheels'),(154,'figures'),(158,'foldout'),(182,'plants-and-jars'),(205,'stars')] if n<=lim)
def gather():
    blocks=split()
    docs={n:('anchor' if k==93 else 'test' if k%2==0 else 'development') for n,(_,k) in blocks.items()}
    save('data/split.tsv',(dict(scan=n,block=v[1],set=docs[n]) for n,v in blocks.items()))
    raw=project(docs)
    physical={int(r):(int(line),int(r)==runs[0]) for n in docs for line,runs in mapdata[str(n)]['rows'].items() for r in runs}
    sheets=collections.defaultdict(list)
    for w in rows(words):
        n,j,r=map(int,[w['scan'],w['segment'],w['word']])
        if n not in docs or j>=900:continue
        ms=raw[n,r]
        length=len(ms)
        token=''.join('?' if m[6]=='1' else m[5] for m in ms)
        assert len(token)==length
        row,initial=physical.get(r,('',False))
        sheets[docs[n]].append(dict(scan=n,block=blocks[n][1],region=region(n),folio=w['folio'],segment=j,row=row,
            initial=int(initial),word=r,before=w['before'],after=w['after'],
            text=token if ms and not (w['features'] or w['span'] or any(m[11]=='1' for m in ms)) else '?',
            ink=' '.join(m[2] for m in ms),codes=' '.join((m[4] or m[3]) for m in ms),
            box=w['box'],rotation=w['rotation'],tentative=''.join(m[6] for m in ms)))
    for k,data in sheets.items():
        save('data/'+k+'.tsv',data)
        print(k,len(data),'runs')
if __name__=='__main__':gather()
