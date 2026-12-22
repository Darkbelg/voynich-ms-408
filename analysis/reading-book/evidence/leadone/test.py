"""From analysis/reading-book run python3 -B -m evidence.leadone.test"""
from collections import Counter, defaultdict
from itertools import combinations, groupby
from pathlib import Path

from ..model import book, rows, write, trans, PARTS, RESERVE

HERE = Path(__file__).resolve().parent
SKIP = PARTS | {129, 130}


def tag(a):
    if a is None:
        return ''
    return '+'.join(m[2] or m[1] for m in a.ms) if a.codes else '?'


def ref(a):
    if not a:
        return ''
    def part(m):
        aliases=m[6] if len(m)>6 else []
        return (str(m[0]) + ('.'+str(m[3]) if m[3] else '')
                + ''.join('='+str(k) for k in aliases))
    return ','.join(map(part,a.ms))


def box(sites):
    return ' '.join(str(f(a.box[i] for a in sites)) for i, f in enumerate((min,min,max,max)))


def gap(a,b):
    return b.box[0]-a.box[2] if a and b else None


def select():
    pages = {p['scan']:p for p in book() if p['scan'] not in SKIP}
    corpus = [r for rs in rows(pages.values()).values() for r in rs if not r.bad]
    prev = {r.next:r for r in corpus if trans(r) and not r.end}
    targets, ones = [], []
    for r in corpus:
        start = dict(split='reserve' if r.s in RESERVE else 'development', scan=r.s,
                     folio=pages[r.s]['label'], row=r.n, kind=r.kind)
        for seg, group in groupby(r.sites,key=lambda a:a.seg):
            S = list(group)
            for i,a in enumerate(S):
                if a.codes==(1,):
                    p = S[i-1] if i else None
                    b = S[i+1] if i+1<len(S) else None
                    wrap = r.next.sites[0] if not b and r.sites[-1]==a and trans(r) and not r.end else None
                    ones.append(dict(start, segment=seg, ink=ref(a), xyxy=box([a]), prev=ref(p),
                                     prev_form=tag(p), next=ref(b), next_form=tag(b),
                                     before=gap(p,a) if r.kind=='line' else None,
                                     after=gap(a,b) if r.kind=='line' else None,
                                     wrap=ref(wrap), wrap_form=tag(wrap)))
                if a.codes!=(87,) or i+1>=len(S) or S[i+1].codes!=(3,):
                    continue
                j=i+2
                while j<len(S) and S[j].codes==(296,):
                    j+=1
                n=j-i-2
                if n>4 or [v.codes for v in S[j:j+2]]!=[(64,),(75,)]:
                    continue
                h=int(i>0 and S[i-1].codes==(1,))
                lo,hi=i-h,j+2
                L,R=S[:lo],S[hi:]
                role = ('inside' if L else 'join' if S[0]!=r.sites[0] else
                        'wrap' if r in prev else 'start')
                p=L[-1] if L else prev[r].sites[-1] if role=='wrap' else None
                b=R[0] if R else None
                targets.append(dict(start,segment=seg,role=role,whole_row=int(len(r.sites)==hi-lo),
                               prev=ref(p),prev_form=tag(p),prev_last=p.last if p else None,
                               G1=h,opening=S[lo].ink,ring=a.ink,tip=tag(S[i+1]),cups=n,
                               final=S[hi-1].ink,sites=' '.join(map(ref,S[lo:hi])),xyxy=box(S[lo:hi]),
                               next=ref(b),next_form=tag(b),before=gap(p,S[lo]) if L and r.kind=='line' else None,
                               inside=' '.join(str(gap(x,y)) for x,y in zip(S[lo:hi-1],S[lo+1:hi])) if r.kind=='line' else '',
                               after=gap(S[hi-1],b) if r.kind=='line' else None,
                               left=tuple(map(tag,L[::-1])),right=tuple(map(tag,R))))
    return targets,ones


def common(L,R):
    n=0
    for a,b in zip(L,R):
        if a!=b or '?' in a:
            break
        n+=1
    return n


def comparison(items):
    # Compare exact site/variant names even if both G3 sites lack review.
    groups=defaultdict(list)
    for t in items:
        if t['kind']=='line' and t['role']=='inside' and t['prev_last']:
            groups[t['scan'],t['prev_form'],t['tip'],t['cups']].append(t)
    pairs=[]
    for group in groups.values():
        for a,b in combinations(group,2):
            if a['row']==b['row']:
                continue
            left=common(a['left'],b['left'])
            right=common(a['right'],b['right'])
            wide=all(x is not None and 20<=x<=150 for t in (a,b) for x in (t['before'],t['after']))
            pairs.append(dict(split=a['split'],scan=a['scan'],ring_a=a['ring'],ring_b=b['ring'],
                              G1_a=a['G1'],G1_b=b['G1'],diff=int(a['G1']!=b['G1']),
                              left=left,right=right,wide=int(wide),cups=a['cups'],tip=a['tip'],
                              prev=a['prev_form'],next_a=a['next_form'],next_b=b['next_form']))
    return pairs


def runs(items):
    # Adjacent units, independently of spacing. Ink IDs need not be consecutive.
    starts={t['sites'].split()[0]:t for t in items if t['kind']=='line'}
    pool=defaultdict(Counter)
    for t in starts.values():
        if t['role']=='inside' and t['prev_form']=='G75':
            pool[t['scan'],t['tip'],t['cups']][t['G1']]+=1
    out=[]
    for a in starts.values():
        if not a['next']:
            continue
        b=starts.get(a['next'])
        if not b or a['cups']!=b['cups'] or a['tip']!=b['tip']:
            continue
        # Probability of a switch under random assignment with fixed margins.
        chance=None
        if a['role']=='inside' and a['prev_form']=='G75':
            freqs=pool[a['scan'],a['tip'],a['cups']]
            n=sum(freqs.values())
            assert b['role']=='inside' and b['prev_form']=='G75' and n>=2
            chance=2*freqs[0]*freqs[1]/(n*(n-1))
        out.append(dict(split=a['split'],scan=a['scan'],row=a['row'],ring_a=a['ring'],ring_b=b['ring'],
                        cups=a['cups'],tip=a['tip'],G1_a=a['G1'],G1_b=b['G1'],prev=a['prev_form'],
                        middle=a['after'],diff=int(a['G1']!=b['G1']),after75_expected=chance))
    # Consecutive pairs in a triple count twice. Also report maximal chains.
    links={t['ring_a']:t['ring_b'] for t in out}
    children=set(links.values())
    chains=[]
    byring={a['ring']:a for a in items}
    for k in links:
        if k in children:
            continue
        chunk=[byring[k]]
        while k in links:
            k=links[k]
            chunk.append(byring[k])
        a=chunk[0]
        chains.append(dict(split=a['split'],scan=a['scan'],row=a['row'],tip=a['tip'],cups=a['cups'],
                           length=len(chunk),start=a['opening'],end=chunk[-1]['final'],
                           rings=' '.join(str(t['ring']) for t in chunk),
                           G1=' '.join(str(t['G1']) for t in chunk),
                           middle=' '.join(str(t['after']) for t in chunk[:-1])))
    assert sum(c['length']-1 for c in chains)==len(out)
    write(HERE/'chains.tsv',chains)
    return out


def summarize(targets,pairs,adj):
    out=[]
    for split in ('development','reserve'):
        ps=[a for a in pairs if a['split']==split]
        for name,group in [('same prior',ps),('both sides',[a for a in ps if a['right']]),
                           ('both sides wide',[a for a in ps if a['right'] and a['wide']]),
                           ('three each side',[a for a in ps if min(a['left'],a['right'])>=3]),
                           ('adjacent',[a for a in adj if a['split']==split]),
                           ('adjacent after G75',[a for a in adj if a['split']==split and a['after75_expected'] is not None])]:
            out.append(dict(split=split,control=name,scans=len({a['scan'] for a in group}),
                            sites=len({a[k] for a in group for k in ('ring_a','ring_b')}),
                            pairs=len(group),switches=sum(a['diff'] for a in group),
                            scans_with_switch=len({a['scan'] for a in group if a['diff']}),
                            expected=round(sum(a['after75_expected'] for a in group),3)
                            if name=='adjacent after G75' else None))
    write(HERE/'contrasts.tsv',out)
    counts=Counter((a['split'],a['kind'],a['role'],a['cups'],a['G1']) for a in targets)
    write(HERE/'counts.tsv',[dict(split=s,kind=k,role=r,cups=n,G1=h,cases=counts[s,k,r,n,h])
                             for s,k,r,n,h in sorted(counts)])


if __name__=='__main__':
    targets,ones=select()
    pairs=comparison(targets)
    adj=runs(targets)
    write(HERE/'family.tsv',[{k:v for k,v in a.items() if k not in ('left','right')} for a in targets])
    write(HERE/'triangles.tsv',ones)
    write(HERE/'matched.tsv',pairs)
    write(HERE/'adjacent.tsv',adj)
    summarize(targets,pairs,adj)
