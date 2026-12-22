"""One comparison per row using the same leading shape."""
import sys
from pathlib import Path
from itertools import product
from collections import defaultdict, Counter
import csv,re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from stars import mapdata,symbol
from prepare import project,split,words,rows,here

out=Path(__file__).resolve().parent
def save(name,items):
    with (out/name).open('w') as f:
        writer=csv.DictWriter(f, fieldnames=items[0], delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)

def find():
    scans=[n for n,(s,k) in split().items() if s=='test']
    raw=project(scans)
    segments=defaultdict(list)
    for w in rows(words):
        n,j,r=map(int,[w['scan'],w['segment'],w['word']])
        if n in scans and j<900:
            segments[n,j].append((w,raw[n,r]))
    eligible={}
    for (n,j),runs in segments.items():
        if any(not ms or w['span'] or w['features'] or any(m[11]=='1' for m in ms) for w,ms in runs):continue
        for w,ms in runs: eligible[n,int(w['word'])]=j
    for n in scans:
        lines={int(k):rs for k,rs in mapdata[str(n)]['rows'].items()}
        for k,runs in lines.items():
            previous=[m for r in lines.get(k-1,[]) for m in raw[n,r]]
            if k!=1 and not previous:continue
            end=max([int(m[9]) for m in previous],default=None)
            for run in runs:
                if (n,run) not in eligible:continue
                ms=raw[n,run]
                for a,m,b in zip(ms,ms[1:],ms[2:]):
                    left,mid,right=map(symbol,(a,m,b))
                    if '?' in (left,mid,right) or mid not in '△■' or right not in '◆●':continue
                    ids=[q[2] for q in (a,m,b)]
                    if len(set(ids))!=3:continue
                    x=(int(m[7])+int(m[9]))/2
                    d=x-end if end else None
                    site='top' if d is None else 'under' if d<=-60 else 'clear' if d>=60 else 'edge'
                    yield dict(scan=n,row=k,segment=eligible[n,run],word=run,ink=m[2],left=left,mid=mid,right=right,
                            cls=site,x=x,above_end=end,ids=' '.join(ids),box=' '.join(m[7:11]),
                            text=''.join(map(symbol,ms)))

def pairs(sites,lead='▲',matched=True):
    groups=defaultdict(list)
    for s in sites:
        if lead and s['left']!=lead: continue
        if matched and s['cls']=='edge':continue
        groups[s['scan'],s['row']].append(s)
    for addr,group in groups.items():
        options=[]
        for a,b in product([s for s in group if s['right']=='◆'],[s for s in group if s['right']=='●']):
            if matched and a['cls']!=b['cls']:continue
            if a['segment']!=b['segment'] or a['left']!=b['left']:continue
            if set(a['ids'].split()) & set(b['ids'].split()):continue
            options.append((abs(a['x']-b['x']),a['x'],b['x'],a,b))
        if not options:continue
        dist,_,_,a,b=min(options,key=lambda o:o[:3])
        yield dict(scan=addr[0],row=addr[1],cls=a['cls'],segment=a['segment'],left=a['left'],
                   pair=a['mid']+b['mid'],distance=dist,diamondFirst=int(a['x']<b['x']),
                   diamondInk=a['ink'],cupInk=b['ink'],diamondRun=a['text'],cupRun=b['text'])

if __name__=='__main__':
    for packet in ('reader','test'):
        direct=defaultdict(Counter)
        for line in (here/(packet+'.txt')).read_text().splitlines():
            addr,t=line.replace('^','').split('\t')
            a,b=[re.search('▲([△■])'+r,t) for r in '◆●']
            if a and b: direct[int(addr[:3])%3==0][a[1]+b[1]]+=1
        print('First per segment',packet,dict(direct))
    sites=list(find())
    save('sites.tsv',sites)
    print('Eligible horizontal examples after ▲',Counter((s['right'],s['mid']) for s in sites if s['left']=='▲'))
    for i,(lead,match) in enumerate([('▲',True),(None,True),('▲',False)]):
        p=list(pairs(sites,lead,match))
        print('left',lead,'match',match,len(p),Counter(r['pair'] for r in p))
        save(['pairs.tsv','all-left.tsv','any-space.tsv'][i],p)
        for o in ['△■','■△']:
            sel=[r for r in p if r['pair']==o]
            print(o,'scans',len(set(r['scan'] for r in sel)),'blocks',len(set(split()[r['scan']][1] for r in sel)),
                  'placement',Counter(r['cls'] for r in sel),'diamond on left',sum(r['diamondFirst'] for r in sel))
