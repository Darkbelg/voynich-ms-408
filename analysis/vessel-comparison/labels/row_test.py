"""Reproduce the line join test from current whole locations, without changing book divisions."""
from positions import A, CURRENT, HERE, Counter, csv, rows, records
from contrast import pair
from collections import defaultdict


def starts():
    selected = {r['ink']:r for r in rows(HERE/'contrast.tsv')
                if r['before']=='edge' and r['tight']=='True' and r['x'] in pair}
    assert len(selected)==58
    blocks = { (r['left_ink'],r['right_ink']):r['kind']
              for phase in ('development','reserved')
              for r in rows(A/f'reading-book/evidence/wrap/{phase}-sites.tsv')
              if r['kind'] in ('wrap','entry')}
    panel = {(r['word'],r['ink']):r['panels'] for r in rows(CURRENT/'locations.tsv')}
    lines = {(s,n):line for s,n,k,line in records() if k=='line'}
    def side(m):
        return panel[m[2],m[1]]
    def joins(l,r):
        return l and r and side(l[-1])==side(r[0]) and side(l[-1]).isdigit()
    crossing = []
    out = []
    counts = Counter()
    for (s,n),line in lines.items():
        prev = lines.get((s,n-1),[])
        nxt = lines.get((s,n+1),[])
        if not joins(line,nxt):
            nxt = []
        if not joins(prev,line):
            prev = []
        if prev:
            counts['joins']+=1
            for cut in (1,2):
                if len(prev)<cut or len(line)<3-cut:
                    continue
                seq = prev[-cut:]+line[:3-cut]
                if seq[0][0]=='G3' and seq[2][0]=='G54':
                    crossing.append((s,n,cut,[m[1] for m in seq],seq[1][0]))
        if len(line)<3 or line[1][1] not in selected:
            continue
        r = selected[line[1][1]]
        assert (s,n)==(int(r['scan']),int(r['row'])) and [m[0] for m in line[:3]]==['G3',r['x'],'G54']
        out.append(dict(scan=s,row=n,panel=side(line[0]),first=line[0][1],ink=line[1][1],answer=r['x'],
                        previous=prev[-1][1] if prev else '',secondlast=(prev[-2][0] or '?') if len(prev)>1 else '',
                        last=(prev[-1][0] or '?') if prev else '',
                        break_type=blocks.get((prev[-1][1],line[0][1]),'unrated') if prev else 'no previous',
                        after=r['after'],following=(nxt[0][0] or '?') if nxt else '',next_ink=nxt[0][1] if nxt else ''))
    assert {r['ink'] for r in out} == set(selected)
    print(counts,'crossing',crossing)
    return out


def evaluate(data):
    def score(sub):
        return dict(Counter(r['answer'] for r in sub))
    for key in ('last','break_type','following'):
        groups=defaultdict(list)
        for r in data:
            groups[r[key]].append(r)
        print(key,{k:score(sub) for k,sub in groups.items()})
    for name,keys in [('base',()),('prev1',('last',)),('prev2',('secondlast','last')),
                      ('next1',('following',)),('sides',('last','after'))]:
        changed=[]
        decided=0
        for r in data:
            examples = [d for d in data if d['scan']!=r['scan'] and
                        all(d[k]==r[k] and r[k] not in ('','?','edge') for k in keys)]
            count=Counter(d['answer'] for d in examples)
            if count['G87']==count['G57']:
                r[name]=r['base']
            else:
                r[name]=count.most_common(1)[0][0]
                decided+=1
            if r[name]!=r['base']:
                changed.append((r['ink'],r['answer']))
        print(name,'right',sum(r[name]==r['answer'] for r in data),'supported',decided,'changed',changed)
    print('misses',[(r['scan'],r['row'],r['last'],r['following'],r['after']) for r in data if r['answer']=='G57'])
    with (HERE/'row-test.tsv').open('w') as f:
        writer=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


if __name__=='__main__':
    evaluate(starts())
