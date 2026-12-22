"""Call with python3 -B. Descriptive contrasts only. No independence of adjacent masks assumed."""
from check import read, Counter, defaultdict, extract, masks
from statistics import mean

def counts(items):
    return [len(items),sum(int(t['known']) for t in items),
            *(sum(t['truth']==t[k] for t in items) for k in ('mode','pair','both','base'))]
def brier(items):
    return [round(mean((float(t[k])-int(t['joint']))**2 for t in items),5) for k in ('cut_base','cut')]
def swap_stats(items):
    if not items:return []
    scans=defaultdict(list)
    for t in items: scans[t['scan']].append(float(t['answer']))
    dist=Counter(float(t['answer']) for t in items)
    return [len(items),dist[1],dist[0],dist[.5],len(scans),round(mean(map(mean,scans.values())),5)]

def check(rows,prefix):
    print('target',prefix or 'earlier')
    pieces=defaultdict(list)
    for t in read(prefix+'prediction.tsv'):
        pieces[t['rule'],t['room']].append(t)
    print('rule, room, incomplete, assigned, seen, exact mode, pair, three, base, [Brier base, three]')
    for (rule,room),group in pieces.items():
        subset=[t for t in group if int(t['available'])]
        print(rule,room,len(group)-len(subset),*counts(subset),brier(subset) if rule=='mixed' else '')
        if rule=='mixed':
            for joint in ('0','1'):
                part=[t for t in subset if t['joint']==joint]
                print('  joint',joint,*counts(part))
        if rule=='wide':
            for fold in (('7',) if prefix else map(str,range(7))):
                part=[t for t in subset if t['fold']==fold]
                print('  fold',fold,*counts(part))
            for n in range(1,4):
                part=[t for t in subset if min(3,len(t['truth'].split()))==n]
                print('  length',n,*counts(part))
            print('  no echo',*counts([t for t in subset if t['echo']=='0']))
            part=[t for t in subset if len(t['truth'].split())>=3 and len(t['both'].split())==len(t['truth'].split())]
            print('  length correct 3+',*counts(part),'interior',sum(int(t['inner']) for t in part))
            print('  edges',sum(int(t['start']) for t in subset),sum(int(t['end']) for t in subset))
            print('  hits',[(t['first'],t['last']) for t in subset if t['truth']==t['both']][:5])
    # Require exactly the same underlying cut pair and assigned content for all three positions.
    coord={(s,m.ink):(n,m.seg,i) for (s,n),r in rows.items() for i,m in enumerate(r)}
    D={}
    for rule,shift in [('left',-1),('wide',0),('right',1)]:
        def key(t):
            s=int(t['scan'])
            n,seg,x=coord[s,int(t['first'])]
            y=coord[s,int(t['last'])][2]
            return s,n,seg,x-shift,y-shift
        D[rule]={key(t):t for t in pieces[rule,'0'] if int(t['available'])}
    common=set.intersection(*(set(d) for d in D.values()))
    for rule,lookup in D.items():print('  matched',rule,*counts([lookup[k] for k in common]))
    print('swaps, win, loss, tie, scans, scan-average score')
    pairs=[t for t in read(prefix+'swap.tsv') if t['rule']=='wide']
    def positions(t):
        return [coord[int(t['scan']),int(t[k])] for k in ('a','b')]
    def overlap(t):
        (n,seg,x),(m,other,y)=positions(t)
        return n==m and seg==other and y-x-len(t['left'].split())<3
    print('all',swap_stats(pairs))
    print('overlap',swap_stats([t for t in pairs if overlap(t)]))
    known=[t for t in pairs if int(t['known'])]
    print('known',swap_stats(known))
    print('known, disjoint',swap_stats([t for t in known if not overlap(t)]))
    strict=[t for t in known if t['echo']=='0' and t['tags']=='1' and t['pos']=='1'
        and positions(t)[0][0]!=positions(t)[1][0]]
    print('same edge tags, segment third, different rows, both known, no echo',swap_stats(strict))
    strict2=[t for t in strict if t['left'].count('+')==t['right'].count('+')]
    print('also equal expanded length',swap_stats(strict2))
    print('distinct groups in these swaps',len({t[k] for t in strict2 for k in ('a','b')}))
    for f in ('0','1','2','3','4','5','6','7'):
        dist=swap_stats([t for t in strict2 if t['fold']==f])
        if dist:print(' fold',f,dist)
if __name__=='__main__':
    rows,detached,_=extract()
    for prefix in ('new-',''): check({k:r for k,r in rows.items() if k not in detached},prefix)
