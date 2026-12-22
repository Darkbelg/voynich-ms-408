"""Check the symbols-only observation against the physical rows and earlier marginal star records."""
from prepare import *
import json, statistics
from collections import Counter
import itertools

mapdata=json.loads((analysis/'parallel/lines/map.js').read_text().split('=',1)[1].rstrip(';\n'))
ys={int(t[0]):list(map(int,t[1:])) for t in (l.split() for l in (analysis/'star-pages/readers/end.md').read_text().splitlines() if re.match(r'^\d{3}  ',l))}
scans=[n for n,(name,k) in split().items() if name=='test' and n in ys]
def symbol(m):return '?' if m[6]=='1' else m[5]
def row_data():
    raw=project(scans)
    for n in scans:
        p=mapdata[str(n)]
        lines={int(k):sum((raw[n,run] for run in words),[]) for k,words in p['rows'].items()}
        assert list(lines)==list(range(1,len(lines)+1)) and all(lines.values())
        # Centres of leftmost five signs, taking a median to reduce influence of unusual heights.
        y={k:round(statistics.median((int(m[8])+int(m[10]))/2 for m in line[:5])) for k,line in lines.items()}
        nearest=[min(y,key=lambda k:abs(y[k]-sy)) for sy in ys[n]]
        starts=p.get('stars',nearest)
        print(n,len(lines),'starts',starts,'estimated stars',len(nearest),'unique',len(set(nearest)),
              'max vertical gap',max(abs(y[k]-sy) for k,sy in zip(nearest,ys[n])))
        if n==203:print('nearest',nearest)
        for k,line in lines.items():
            text=''.join(map(symbol,line))
            prev=max(int(m[9]) for m in lines[k-1]) if k>1 else None
            yield dict(scan=n,row=k,start=int(k in starts),source='reviewed' if 'stars' in p else 'estimated',
                       y=y[k],starDistance=min(abs(y[k]-sy) for sy in ys[n]),prevEnd=prev,
                       first=line[0][2],text=text),line

def score(rows,pat):
    return [sum(r['start']==s and bool(pat(r['text']))==v for r in rows) for s,v in [(1,True),(1,False),(0,True),(0,False)]]
def save(name,items):
    with (here/name).open('w') as f:
        out=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)
def main():
    data=list(row_data())
    allrows=[r for r,l in data]
    tall=[]
    for r,line in data:
        for i,m in enumerate(line):
            if symbol(m) not in '△■':continue
            x=(int(m[7])+int(m[9]))/2
            d=x-r['prevEnd'] if r['row']>1 else None
            tall.append(dict(scan=r['scan'],row=r['row'],start=r['start'],position=i+1,ink=m[2],token=symbol(m),
                             site='top' if d is None else 'under' if d<=-60 else 'clear' if d>=60 else 'edge',
                             distance=d,box=' '.join(m[7:11]),context=('^'+r['text']+'$')[i:i+3]))
    save('rows.tsv',allrows)
    save('tall.tsv',tall)
    for subset in [*[[n] for n in scans],[s for s in scans if s!=203],scans]:
        rr=[r for r in allrows if r['scan'] in subset]
        print('scans',subset, 'true positive, missed, false positive, true negative')
        for label,pat in [('any',lambda t:'△' in t),('later',lambda t:'△' in t[1:]),('any square',lambda t:'■' in t)]:
            if len(subset)==1 and subset!=[203] and label!='any':continue
            print(label,score(rr,pat), 'without first row',score([r for r in rr if r['row']>1],pat))
        if len(subset)==1 and subset!=[203]:continue
        print('Tall forms per site (triangle, square)')
        for k in ['under','edge','clear','top']:
            print(k,*[[sum(t['scan'] in subset and t['site']==k and t['start']==b and t['token']==s for t in tall)
                        for s in '△■'] for b in [1,0]])
if __name__=='__main__':main()
