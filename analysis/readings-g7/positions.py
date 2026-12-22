"""Positions of candidate openings and repeated formulae, including negative controls."""
from frames import *
verify('lock.sha256')
near=[set(p.split()) for p in ['G2 G5','G3 G7','G4 G6','G63 G64','G54 G75']]
def slant(s):
    return {s[:j]+s[j+1:] for j,g in enumerate(s) if j and s[j-1]==g=='G8'}
def distance(target,observed):
    if target==observed:return 'exact'
    if len(target)!=len(observed):
        if observed in slant(target) or target in slant(observed):return 'slant'
        return None
    diff=[(a,b) for a,b in zip(target,observed) if a!=b]
    if len(diff)!=1:return None
    a,b=diff[0]
    return 'unknown' if b=='?' else 'similar' if {a,b} in near else 'arbitrary'
modes={'exact':{'exact'},'visual':{'exact','slant','unknown','similar'},'loose':{'exact','slant','unknown','similar','arbitrary'}}
def frames():
    choices=json.loads((DES/'choices.json').read_text())
    matches=[];score=[]
    for stage in ['fit','check']:
        for name,f in choices.items():
            f=tuple(f)
            seen=[]
            for r in eligible(stage):
                w=window(r,name)
                if w is None:continue
                q,start,stop=w
                if len(q.marks)<start+len(f):continue
                hit=set()
                for j in range(start,min(stop,len(q.marks))):
                    for length in (4,3,5):
                        if j+length>len(q.marks):continue
                        word=q.marks[j:j+length]
                        d=distance(f,word)
                        if not d:continue
                        hit.add(d)
                        matches.append(dict(stage=stage,name=name,scan=r.n,row=r.i,star=r.star,initial=r.marks[0],
                                   target=int(first(r,'strict',name)),at_row=q.i,start=j+1,observed=' '.join(word),
                                   mode=d,ink=' '.join(q.ink[j:j+length])))
                seen.append((r,hit))
            for model in families:
                for star in (1,0):
                    for positive in (1,0):
                        cases=[(r,h) for r,h in seen if r.star==star and first(r,model,name)==positive]
                        for test,allowed in modes.items():
                            yes=[r for r,h in cases if h&allowed]
                            score.append(dict(stage=stage,name=name,family=model,star=star,initial=positive,
                                    test=test,pattern=' '.join(f),hits=len(yes),rows=len(cases),leaves=len({r.leaf for r in yes})))
    save(RES/'frames.tsv',score)
    save(RES/'frame-hits.tsv',matches)
def passages(stage):
    stars=defaultdict(list)
    for d in read(BLOCK/'tests/stars.tsv'):
        stars[int(d['scan'])].append(int(d['row']))
    for n,ids in stars.items():
        for i,j in zip(ids,ids[1:]):
            if i<=0 or j<=i or rows[n,i].stage!=stage:continue
            block=[rows[n,k] for k in range(i,j)]
            if all(r.ok for r in block) and rows[n,j].ok:yield block
def positions():
    output=[];log=[]
    for stage in ['fit','check']:
        blocks=list(passages(stage))
        for model,fam in list(families.items())+[('G3',{'G3'})]:
            def token(s):return sum(m in fam for m in s)
            def rowcount(r):return token(r.marks)
            def count(b):return sum(map(rowcount,b))
            def opens(r):return int(r.marks[0] in fam)
            for b in blocks:
                log.append(dict(stage=stage,family=model,scan=b[0].n,first=b[0].i,last=b[-1].i,lines=len(b),
                           starts=opens(b[0]),opening=rowcount(b[0]),later=count(b[1:]),opening_ink=b[0].ink[0],
                           hits=' '.join(k for r in b for m,k in zip(r.marks,r.ink) if m in fam)))
            def add(name,hits,total):
                output.append(dict(stage=stage,family=model,position=name,hits=hits,n=total,rate=round(hits/total,6) if total else ''))
            for name,check in [('at_least_one',lambda b:count(b)>0),('repeated',lambda b:count(b)>1),
                               ('any_later',lambda b:count(b[1:])>0),('opening_only',lambda b:opens(b[0]) and count(b)==1),
                               ('interior_only',lambda b:not opens(b[0]) and count(b)>0)]:
                add(name,sum(check(b) for b in blocks),len(blocks))
            both=[b for b in blocks if len(b)>1 and min(len(r.marks) for r in b[:2])>=25]
            for j in range(2):
                add('row%d_positions2-25'%(j+1),sum(token(b[j].marks[1:25]) for b in both),24*len(both))
                add('row%d_with_hit2-25'%(j+1),sum(token(b[j].marks[1:25])>0 for b in both),len(both))
            for name,subset in [('first',[b[0] for b in blocks]),('second',[b[1] for b in blocks if len(b)>1]),
                                ('second_after_other',[b[1] for b in blocks if len(b)>1 and not opens(b[0])]),
                                ('second_after_same',[b[1] for b in blocks if len(b)>1 and opens(b[0])]),
                                ('later',[r for b in blocks for r in b[2:]]),('all_after',[r for b in blocks for r in b[1:]])]:
                add(name+'_start',sum(map(opens,subset)),len(subset))
                add(name+'_internal',sum(token(r.marks[1:]) for r in subset),sum(len(r.marks)-1 for r in subset))
    save(RES/'positions.tsv',output)
    save(RES/'blocks.tsv',log)
if __name__=='__main__':frames();positions()
