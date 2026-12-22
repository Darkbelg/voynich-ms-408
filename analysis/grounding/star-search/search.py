"""Look up star-adjacent inscriptions, keeping each way of relaxing identity separate."""
from corpus import *
from itertools import product
def source_type(tag):
    if tag.startswith('Z'):return 'zodiac'
    if tag in ('R123','R124'):return 'cluster'
    return {'S':'field','R':'wheel','V':'paired','F':'fish'}[tag[0]]
def status(ws):
    return 'no writing indexed' if not ws else 'unresolved' if '?' in sig(ws) else 'single' if len(ws)==1 else 'divided'
def compact(ws):return sig(ws).replace(' ','')
def boundary(ws):
    return ' | '.join(index[a]['after'] if (index[a]['n'],index[a]['s'])==(index[b]['n'],index[b]['s']) else 'separate' for a,b in zip(ws,ws[1:]))
def ids(ws):return ' '.join(map(str,ws))
def build_groups():
    groups={}
    for t,ws in sites.items():
        groups[t]=list(ws)
        if len(ws)>1:
            for j,w in enumerate(ws,1):groups[t+'.'+str(j)]=[w]
    return groups
queries=build_groups()
actual=[r for r in words if r['use']]
partial=[r for r in words if not r['skip'] and '?' in r['k']]
known=defaultdict(list)
for r in actual:known[r['k']].append(r['w'])
oldread={z['ink']:z for f in (root/'../../parallel/review').glob('*/compare.tsv') for z in read(f) if z.get('role')=='target' and 'reader1' in z}
openink={z['ink']:z for z in read('../../parallel/review/open.tsv')}
def basecode(x):
    return re.sub(r'(G9|G63)[ab]',r'\1',re.sub(r'[\[\] ]','',x))
def holes(ws):
    return [m[2] for w in ws for m in marks[w] if m[6]=='1' or m[5]=='?']
def consider(pattern,full):
    # A missing box can cover more than one component. Keep two visible anchors.
    if pattern.count('?') not in (1,2) or len(pattern.replace('?',''))<2 or not (len(pattern)<=len(full)<=len(pattern)+3*pattern.count('?')):return []
    return [x for x in product(range(1,5),repeat=pattern.count('?')) if sum(x)==len(full)-len(pattern)+pattern.count('?') and fits(pattern,full,x)]
def fits(pattern,full,widths):
    i=0;j=iter(widths)
    for c in pattern:
        if c=='?':i+=next(j)
        elif c==full[i]:i+=1
        else:return False
    return True
def need(k,target,ws,widths):
    i=0;z=iter(widths);pieces=[];votes=[];gaps=holes(ws)
    for c in k:
        if c=='?':
            n=next(z);x=target[i:i+n];i+=n
            data=oldread.get(gaps[len(pieces)],{})
            pieces.append(x)
            votes.append(sum(basecode(data.get('reader'+str(j),''))==codes(x).replace(' ','+') for j in (1,2)))
        else:i+=1
    return '+'.join(pieces),min(votes)
# Each pair represents one possible confusion, never a global substitution.
rivals=[('◆','●●'),('◉','◆'),('◉','●●'),('▲','●'),('▲','✦'),('◈','★'),('◈','▷'),('◈','□'),('▷','□'),('■','△'),('◣','◤'),('◣','■'),('◤','△'),('✦','●▼'),('✦','✚'),('▽','✚'),('✚','□'),('★','▲'),('✦▼▷','✦▼▼▷'),('✦▼▼▷','✦▼▼▼▷')]
def changes(k):
    for x,y in rivals:
        for a,b in [(x,y),(y,x)]:
            for i in range(len(k)-len(a)+1):
                if k[i:i+len(a)]==a:yield k[:i]+b+k[i+len(a):],str(i+1)+' '+a+'→'+b
def spans():
    for ws in segments.values():
        for i,w in enumerate(ws):
            if not index[w]['use']:continue
            for j in range(i+1,min(len(ws),i+4)):
                if not index[ws[j]]['use'] or index[ws[j]]['p']!=index[w]['p']:break
                yield ws[i:j+1]
targets={sig(ws) for ws in queries.values() if ws and '?' not in sig(ws)}
joins=defaultdict(list);embedded=defaultdict(list)
flat={s.replace(' ','') for s in targets}
for vs in spans():
    if sig(vs) in targets or compact(vs) in flat:joins[compact(vs)].append(vs)
for k,ww in known.items():
    for i in range(len(k)):
        for j in range(i+2,len(k)+1):
            t=k[i:j]
            if t!=k and t in flat:embedded[t].extend((w,i) for w in ww)
def matches(ws):
    if not ws:return
    q=sig(ws);k=compact(ws)
    if '?' in k:
        for full,ww in known.items():
            for lengths in consider(k,full):
                text,vote=need(k,full,ws,lengths)
                for w in ww:yield 'source gap',[w],text,vote
        return
    for w in known.get(k,[]):yield ('exact' if len(ws)==1 else 'source joined'),[w],'',0
    for vs in joins[k]:
        if q==sig(vs):yield 'same divisions',vs,boundary(vs),0
        elif all('possible' in index[w]['after'] for w in vs[:-1]):yield 'possible space',vs,boundary(vs),0
        else:yield 'clear space',vs,boundary(vs),0
    if len(k)<3:return
    for w,i in embedded[k]:yield 'inside',[w],str(i+1),0
    # Long divided sources are kept whole on this pass. Individual parts have their own results.
    for r in partial:
        for lengths in consider(r['k'],k):
            text,vote=need(r['k'],k,[r['w']],lengths)
            yield ('one gap' if lengths==(1,) else 'wider gap' if len(lengths)==1 else 'two gaps'),[r['w']],text,vote
    if len(k)>=4:
        for t,detail in dict(changes(k)).items():
            for w in known.get(t,[]):yield 'lookalike',[w],detail,0
def search():
    for tag,ws in queries.items():
        seen=set()
        for kind,vs,detail,vote in matches(ws):
            if set(ws)&set(vs):continue
            a=index[ws[0]];r=index[vs[0]]
            key=(kind,*vs,detail)
            if key in seen:continue
            seen.add(key)
            yield dict(site=tag,source=sig(ws),target=sig(vs),mode=kind,detail=detail,prior_votes=vote if 'gap' in kind else '',scan=r['n'],panel=r['p'],section=r['sec'],different_scan=int(a['n']!=r['n']),runs=ids(vs),firm=int('possible' not in r['before']+index[vs[-1]]['after']),gap_ink=' '.join(holes(ws if kind=='source gap' else vs)))
if __name__=='__main__':
    rows=list(search())
    print(len(rows),Counter(z['mode'] for z in rows))
    save('matches.tsv',rows)
    save('sources.tsv',[dict(site=t,kind=source_type(t.split('.')[0]),status=status(ws),runs=ids(ws),signs=sig(ws),codes=codes(sig(ws)),internal=boundary(ws),panel=index[ws[0]]['p'] if ws else 'f72r2',subject=wheels[int(t.split('.')[0][1:])-1]['subject'] if t.startswith('Z') else '') for t,ws in queries.items()])
    save('places.tsv',[loc(w) for w in sorted({int(x) for z in rows for x in z['runs'].split()} | {w for ws in queries.values() for w in ws})])
    print(hashlib.sha256((root/'book.tsv.tmp').read_bytes()).hexdigest())
