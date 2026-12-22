"""Blind to the reserved scans by default. See README.md for interpretation."""
import argparse, itertools, random, sys
from pathlib import Path
from collections import Counter, defaultdict
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as c

TESTS=('123','321','112233','332211','1122','2211','2233','3322','1212','2121','2323','3232','1221','2112','2332','3223')
TESTSET=set(TESTS)
CU=['G8','G296']
REPS=999
SEED=408236
def blocks(rows):
    # A missing line, new star, page turn or marked stop ends the block.
    signs=[]; prev=None
    for r in rows:
        if r.k!='line': continue
        if signs and (r.star or r.s!=prev.s or r.n!=prev.n+1):
            yield signs
            signs=[]
        for j,e in enumerate(r.e):
            signs.append((r,j))
            if e[0]=='stop':
                yield signs
                signs=[]
        prev=r
    if signs: yield signs

def letters(block):
    return [r.strict[j] if c.ok(r,j,j+1) else '?' for r,j in block]

def clusters(block,t):
    # Maximal within line. Disallow intervening gaps and line-crossing.
    sites=defaultdict(list)
    i=0
    while i<len(t):
        k=i+1;r,j=block[i]
        while k<len(t) and t[k]==t[i] and block[k][0]==r: k+=1
        if t[i]!='?':
            good=all(e[0]=='none' and e[1]=='joined' for e in r.e[j:j+k-i-1])
            sites[t[i]].append((i,k,good))
        i=k
    return sites

def contexts(t,quad):
    (a,b),(d,e),(f,g),(h,i)=[z[:2] for z in quad]
    # Compare outside the quantities, without consuming another matched slot.
    left=0
    while a>left and f-e>left and t[a-1-left]==t[f-1-left]!='?': left+=1
    right=0
    while f-e>right and len(t)-i>right and t[e+right]==t[i+right]!='?': right+=1
    return left,right

def windows(block):
    t=letters(block)
    for code,sites in clusters(block,t).items():
        if len(sites)<3:continue
        for size in (3,4,6):
            for start in range(len(sites)-size+1):
                w=sites[start:start+size]
                if not all(s[2] for s in w): continue
                gaps=[y[0]-x[1] for x,y in zip(w,w[1:])]
                if min(gaps)<1 or max(gaps)>36:continue
                a,b=w[0][0],w[-1][1]
                if '?' in t[a:b]: continue
                r,j=block[a]
                if block[b-1][0].n-r.n>3:continue
                n=''.join(str(y-x) for x,y,_ in w)
                left,right=contexts(t,w) if size==4 else (0,0)
                # Same two-sign envelope around all four is a weak ordinal cue.
                env={(tuple(t[max(0,x-1):x]),tuple(t[y:y+1])) for x,y,_ in w}
                flag=int(size==4 and min(left,right)>=3 and len(env)>1)
                yield code,n,left,right,flag,w,t,r.s

def audit(block,a,b):
    # One row may contain several locations, separated by a vertical bar.
    parts=[]
    for r,group in itertools.groupby(block[a:b],lambda x:x[0]):
        ids=[j for _,j in group]
        q=r.at(ids[0],ids[-1]+1)
        parts.append(f"{r.id}:{q['first']}.{q['part']}-{q['last']}.{q['lastpart']}@{q['box']}")
    return ' | '.join(parts)

def counts(rows):
    found=[]; strata=defaultdict(dict); relevant=[]
    for bi,block in enumerate(blocks(rows)):
        for code,n,left,right,flag,w,t,s in windows(block):
            size=len(w)
            if code in CU and set(n)<=set('123'):
                keys=[]
                for x,y,_ in w:
                    key=(bi,x)
                    strata[s,code,tuple(t[max(0,x-1):x]),tuple(t[y:y+1])][key]=str(y-x)
                    keys.append(key)
                relevant.append((code,flag,keys))
            if n not in TESTS:continue
            a=max(0,w[0][0]-max(left,3));b=min(len(t),w[-1][1]+max(right,3))
            found.append(dict(scan=s,domain=block[a][0].d,code=code,pattern=n,
                 shared_before=left,shared_after=right,frame=flag,
                 slots=' / '.join(audit(block,x,y) for x,y,_ in w),
                 context=audit(block,a,b),strict_groups=c.slug(t[a:b])))
    return found,strata,relevant

def control(strata,relevant):
    # Randomly reassign 1,2,3 lengths only among eligible window slots,
    # within scan + code + immediately preceding and following signs.
    groups=[(tuple(d),list(d.values())) for d in strata.values()]
    varied=set(k for ks,vs in groups if len(set(vs))>1 for k in ks)
    rand=random.Random(SEED); totals=defaultdict(list)
    for it in range(REPS+1):
        lookup={}
        for ks,vs in groups:
            if it: rand.shuffle(vs)
            lookup.update(zip(ks,vs))
        count=Counter()
        for code,flag,keys in relevant:
            n=''.join(lookup[k] for k in keys)
            if n in TESTSET:
                count[code,0,n]+=1
                if flag: count[code,1,n]+=1
        for code in CU:
            for tier in [0,1]:
                for n in TESTS:
                    if not tier or len(n)==4:totals[code,tier,n].append(count[code,tier,n])
    for (code,tier,n),values in totals.items():
        obs=values[0]; null=sorted(values[1:])
        yield dict(code=code,require_frame=tier,pattern=n,observed=obs,
              eligible=sum(1 for g,f,ks in relevant if len(ks)==len(n) and g==code and f>=tier),
              variable=sum(1 for g,f,ks in relevant if len(ks)==len(n) and g==code and f>=tier and any(k in varied for k in ks)),
              mean=round(sum(null)/REPS,3),q025=null[24],q975=null[974],
              p_high=(1+sum(x>=obs for x in null))/(REPS+1))

def latin(t):
    x,a,b,y,d,e=t
    if not (x==y and len(x)>=2 and min(map(len,[a,b,d,e]))>=3):return 0
    if a[:2]!=b[:2] or d[:2]!=e[:2] or a[:2]==d[:2]:return 0
    return 2 if a!=b and d!=e and b[-1]==e[-1] else 1

def phrases(rows):
    out=[]
    for block in blocks(rows):
        t=letters(block)
        groups=[(i,i+k-j) for i,(r,j) in enumerate(block) for start,k in r.groups if j==start and i+k-j<=len(block)]
        for idx in range(len(groups)-5):
            g=groups[idx:idx+6]; a,b=g[0][0],g[-1][1]
            if '?' in t[a:b] or any(h!=j for (_,h),(j,_) in zip(g,g[1:])): continue
            words=[t[i:j] for i,j in g]
            out.append((words,block,a,b))
    return out

def control_latin(ph):
    # Fixed first term and fourth term. Randomize four other positions exactly.
    obs=Counter(); null=Counter(); found=[]
    for words,block,a,b in ph:
        if words[0]!=words[3] or len(words[0])<2:continue
        level=latin(words)
        obs[level]+=1
        for p,q,r,s in itertools.permutations(words[1:3]+words[4:]):
            null[latin([words[0],p,q,words[3],r,s])]+=1
        if level:
            found.append(dict(scan=block[a][0].s,level=level,location=audit(block,a,b),strict_groups=' / '.join(map(c.slug,words))))
    return found,[dict(six_groups=len(ph),eligible=sum(obs.values()),level=i,observed=obs[i],expected=round(null[i]/24,3)) for i in [1,2]]

def run(held):
    rows=[r for r in c.load(release=held) if (r.s in c.HOLD)==held and r.k=='line']
    prefix='held' if held else 'fit'
    def save(name,items,header=None):c.table(HERE/(prefix+'-'+name+'.tsv'),items,header)
    found,strata,relevant=counts(rows)
    save('windows',found,['scan','domain','code','pattern','shared_before','shared_after','frame','slots','context','strict_groups'])
    save('control',control(strata,relevant))
    latin_hits,summary=control_latin(phrases(rows))
    save('latin-hits',latin_hits,['scan','level','location','strict_groups'])
    save('latin-control',summary)
    print(prefix,len({r.s for r in rows}),len(rows),sum(len(r.m) for r in rows),len(found))
    print(Counter((z['code'],z['pattern']) for z in found))
    print('framed',Counter((z['code'],z['pattern']) for z in found if z['frame']))
    print(summary)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--held',action='store_true')
    run(p.parse_args().held)
