"""Recheck the f72r pair and the shorter endings, allowing separators only inside a segment."""
import csv, sys
from pathlib import Path
from collections import Counter
HERE = Path(__file__).parent.resolve()
sys.path.insert(0,str(HERE.parents[1]/'handmer'))
from book import collect
words,runs,segments=collect()
full='G87 G3 G57 G63 G57 G54 G64 G75'.split()
targets = {'pair':full[-3:-1], 'trio':full[-3:], 'full':full}
def area(scan):
    if 127<=scan<=134:return 'zodiac'
    if 121<=scan<=126 or scan==114:return 'sky'
    return 'elsewhere'

total=Counter(area(int(words[w]['scan'])) for w in runs)
hits=Counter()
with (HERE/'positions.tsv').open('w',newline='') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n')
    wr.writerow('sample test position scan folio segment run_first run_last ink_first ink_last gaps left top right bottom angle'.split())
    for (scan,seg),ms in segments.items():
        a=area(scan)
        codes=[m['code'] if m['word'] in runs else None for m in ms]
        for name,t in targets.items():
            n=len(t)
            for i in range(len(ms)-n+1):
                if codes[i:i+n]!=t:continue
                batch=ms[i:i+n]
                start,end=batch[0],batch[-1]
                j,k=start['word'],end['word']
                left,right=(runs[j][0] is start),(runs[k][-1] is end)
                kind='divided' if j!=k else 'alone' if left and right else 'end' if right else 'start' if left else 'middle'
                hits[a,name,kind]+=1
                gaps=' '.join(str(l)+':'+words[m['word']]['before'] for l,m in enumerate(batch) if l and batch[l-1]['word']!=m['word'])
                x,y,r,b=zip(*(m['box'] for m in batch))
                wr.writerow([a,name,kind,scan,words[j]['folio'],seg,j,k,start['id'],end['id'],gaps,
                             min(x),min(y),max(r),max(b),words[j]['rotation']])
with (HERE/'counts.tsv').open('w',newline='') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n')
    kinds=['alone','start','middle','end','divided']
    wr.writerow(['sample','comparable_runs','test',*kinds])
    for a in ('zodiac','sky','elsewhere'):
        for name in targets:
            wr.writerow([a,total[a],name,*(hits[a,name,k] for k in kinds)])
