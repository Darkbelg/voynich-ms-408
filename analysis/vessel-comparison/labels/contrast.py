"""L11 transfer to other contexts."""
from positions import HERE, records, outside, Counter, csv, rows, A, CURRENT

pair = ('G57','G87')


def sites():
    for scan,n,kind,line in records():
        if kind!='line':
            continue
        codes = [m[0] for m in line]
        for j in range(1,len(line)-1):
            a,x,b = codes[j-1:j+2]
            if not (a=='G3' or b=='G54') or not (a and b):
                continue
            left = codes[j-2] if j>=2 else 'edge'
            right = codes[j+2] if j+2<len(line) else 'edge'
            end = codes[j+3] if j+3<len(line) else 'edge'
            frame = a=='G3' and b=='G54' and left=='G87' and end=='G75' and right is not None
            whole = frame and line[j-2][2]==line[j+3][2] and (
                j==2 or line[j-3][2]!=line[j][2]) and (j+4==len(line) or line[j+4][2]!=line[j][2])
            gl,gr = [line[i+1][4][0]-line[i][4][2] for i in (j-1,j)]
            yield dict(scan=scan,row=n,ink=line[j][1],run=line[j][2],before=left,a=a,x=x,b=b,after=right,
                       last=end,gap_l=gl,gap_r=gr,tight=max(gl,gr)<=5,frame=frame,whole=whole,
                       prior=bool(frame and x and (outside(scan) or whole)),variant=line[j-1][3],
                       same_run=line[j-1][2]==line[j+1][2],box=' '.join(map(str,line[j][4])))


def predict(data,keys):
    total = Counter()
    byscan = Counter()
    for r in data:
        k = tuple(r[t] for t in keys)
        total[k,r['x']] += 1
        byscan[k,r['x'],r['scan']] += 1
    for r in data:
        k = tuple(r[t] for t in keys)
        counts = [total[k,v]-byscan[k,v,r['scan']] for v in pair]
        if counts[0]==counts[1]:
            yield r.get('baseline',pair[0])
        else:
            yield pair[counts[1]>counts[0]]


def main():
    data = list(sites())
    with (HERE/'contrast.tsv').open('w') as f:
        wr = csv.DictWriter(f, fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        wr.writeheader()
        wr.writerows(r for r in data if r['a']=='G3' and r['b']=='G54')
    for title,keep in [('earlier',lambda r:r['prior']),('other six',lambda r:r['frame'] and not r['prior']),
                       ('other contexts',lambda r:not r['frame'] and r['a']=='G3' and r['b']=='G54'),
                       ('left only',lambda r:r['a']=='G3' and r['b']!='G54'),
                       ('right only',lambda r:r['a']!='G3' and r['b']=='G54')]:
        for tight in [True,False]:
            group=[r for r in data if keep(r) and (not tight or r['tight']) and r['x']]
            target=[r for r in group if r['x'] in pair]
            print(title, 'tight' if tight else 'all',len(target),len(group),len({r['scan'] for r in group}), Counter(r['x'] for r in group).most_common(6))
            if title in ('earlier','other contexts'):
                for label,keys in [('baseline',()),('left',('before',)),('right',('after',)),('both',('before','after'))]:
                    for r,guess in zip(target,predict(target,keys)):
                        r[label]=guess
                    print(label,sum(r[label]==r['x'] for r in target),len(target),end=' / ')
                print()
    local=[r for r in data if r['a']=='G3' and r['b']=='G54' and r['same_run'] and
           outside(r['scan']) and not r['frame'] and r['x']]
    print('Other unbroken triples',sum(r['x'] in pair for r in local),len(local))
    print('open',[(r['ink'],r['gap_l'],r['gap_r'],r['frame']) for r in data if r['a']=='G3' and r['b']=='G54' and not r['x']][:25])


def material():
    panels = {(r['scan'],r['panel']):r['folio'] for r in rows(A/'rescan/shared/panels.tsv') if r['section']=='H'}
    choices = {r['id']:r['folio'] for r in rows(A/'translation/labels/large.tsv')}
    fragments = {r['vessel']:r['drawings'].split() for r in rows(A/'translation/vessels/vessels.tsv')}
    keys = {'V02':'16110701','V11':'16203501','V43':'18111601'}
    forms = {r['runs']:r['groups'] for r in rows(HERE/'positions.tsv') if r['test']=='whole'}
    matches = {v:set() for v in keys}
    for r in rows(CURRENT/'locations.tsv'):
        folio = panels.get((r['scan'],r['panels']))
        if folio and r['word'] in forms:
            for v,w in keys.items():
                if forms[r['word']]==forms[w]:
                    matches[v].add(folio)
    ordered=sorted(choices)
    original=[(v,f) for v in keys for f in fragments[v]]
    full=original+[('V11',f) for f in ('F025','F079','F095','F026','F075')]
    print('Panels',matches)
    for targets in (original,full):
        def hit(offset):
            return [f for v,f in targets if choices[ordered[(ordered.index(f)+offset)%len(ordered)]] in matches[v]]
        print('Plant matches',len(targets),hit(0),Counter(len(hit(i)) for i in range(1,len(ordered))))


def context():
    stars = {(int(r['scan']),int(r['row'])) for r in rows(A/'blocks/tests/lines.tsv') if r['star']=='1'}
    bands = {}
    for r in rows(A/'shop-inventory/bands/bands.tsv'):
        scan,span = r['segments'].split('.')
        a,b = map(int,span.split('-'))
        for seg in range(a,b+1):
            bands[int(scan),seg]=r['vessel']
    combinations = {('G57','G64'):'V02',('G87','G64'):'V11',('G87','G3'):'V43',('G57','G3'):'foldout'}
    cases=Counter()
    fifth=Counter()
    for scan,n,kind,line in records():
        if kind!='line':
            continue
        c=tuple(m[0] for m in line)
        for i in range(len(c)-5):
            s=c[i:i+6]
            if None in s:
                continue
            head=s[:2]==('G87','G3')
            same=line[i][2]==line[i+5][2]
            whole=same and (not i or line[i-1][2]!=line[i][2]) and (i+6==len(c) or line[i+6][2]!=line[i][2])
            if outside(scan) and whole and s[3]=='G54' and s[5]=='G75':
                fifth[head,s[4]]+=1
            if not head or s[5]!='G75':
                continue
            if scan>=183 and scan<=205:
                cases['late windows']+=1
            if s[3]!='G54' or (s[2],s[4]) not in combinations:
                continue
            v=combinations[s[2],s[4]]
            band=bands.get((scan,int(line[i][1])//1000%1000))
            if 183<=scan<=205 or band:
                start=max((r for t,r in stars if t==scan and r<=n),default=None)
                print(v,band or 'star',scan,n,line[i][1],line[i+5][1],start,'whole',whole)
    print(cases,fifth)


def missing():
    middle=Counter()
    for scan,n,kind,line in records():
        if kind!='line' or scan==92:
            continue
        c=tuple(r[0] for r in line)
        for i in range(len(c)-6):
            if c[i:i+3]!=('G1','G87','G3'):
                continue
            for width in range(1,5):
                j=i+3+width
                if c[j:j+3]!=('G54','G64','G75') or None in c[i+3:j]:
                    continue
                single = line[i][2]==line[j+2][2] and (not i or line[i-1][2]!=line[i][2]) and (
                    j+3==len(line) or line[j+3][2]!=line[j][2])
                if single or c[i+3:j]==('G296','G8'):
                    middle[c[i+3:j],single]+=1
                    print('parallel',scan,line[i][1],line[j+2][1],c[i+3:j],single)
    print(middle)


def edge():
    words={r['word']:r['ink'].split()[:2] for r in rows(CURRENT/'words.tsv')}
    from itertools import product
    target=[r for r in rows(HERE/'contrast.tsv') if r['frame']=='False' and r['x'] in pair
            and r['same_run']=='True' and words[r['run']][1:]==[r['ink']]]
    for cut in (0,5,10):
        keep=[r for r in target if max(int(r['gap_l']),int(r['gap_r']))<=cut]
        print('Run opens at line edge',cut,Counter((r['before']=='edge',r['x']) for r in keep))
        pp=[(a,b) for a,b in product(keep,repeat=2) if a['scan']==b['scan'] and a['before']=='edge' and b['before']!='edge']
        for field in ('scan','variant','after'):
            p=[(a,b) for a,b in pp if a[field]==b[field]]
            print('match',field,Counter((a['x'],b['x']) for a,b in p))
            if cut==5 and field=='after':
                for a,b in p:
                    print(a['ink'],a['x'],a['box'],b['ink'],b['x'],b['box'],a['after'])
        if cut==5:
            per_scan=Counter()
            for scan in {a['scan'] for a,b in pp}:
                votes=sum((a['x']=='G87')-(b['x']=='G87') for a,b in pp if a['scan']==scan)
                per_scan[(votes>0)-(votes<0)] += 1
            print('Within scan, more rings at edge (+1) or inside (-1)',per_scan)
    inner=[r for r in rows(HERE/'contrast.tsv') if r['frame']=='False' and r['x'] in pair and r['tight']=='True' and r['before']!='edge']
    for label,keys in [('baseline',()),('left',('before',)),('right',('after',)),('both',('before','after'))]:
        for r,guess in zip(inner,predict(inner,keys)):
            r[label]=guess
        print('Interior only', label,sum(r[label]==r['x'] for r in inner),len(inner))


if __name__=='__main__':
    main()
    material()
    context()
    missing()
    edge()
