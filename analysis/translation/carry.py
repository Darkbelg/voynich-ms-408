"""Does omitting the descent recover a phrase across a continuing line break?"""
from corpus import *
from random import Random

def main():
    pp=pages()
    ordinary={(s,l[0].line):l for s,ll in pp.items() for l in ll if l and l[0].kind=='line'}
    assert len(ordinary)==sum(bool(l and l[0].kind=='line') for ll in pp.values() for l in ll)
    cuts=defaultdict(list)
    for r in rows(HERE/'stop-ink.tsv'):
        if r['mode']!='index' or r['role']!='continue' or r['shape']=='eye':continue
        s,n=int(r['scan']),int(r['line'])
        a,b=ordinary[s,n],ordinary[s,n+1]
        z=int(r['shape']=='both')
        left=list(units([a],'index'))[-1]
        right=list(units([b],'index'))[0]
        assert addr(left)==r['ink']
        assert a[-1-z].base in ('G54','G63')
        assert not z or a[-1].base=='G75'
        if len(a)<3+z or len(b)<3 or not all(m.certain for m in a[-3-z:]+b[:3]):continue
        cuts[r['sample'],s,z].append((a[-3-z:],b[:3],left,right))
    hits=[];results=[];summary=[]
    for strict in (True,False):
        def query(aa,bb,z,k):
            return seq(aa[:len(aa)-z],strict)+('G75',)*k+seq(bb,strict)
        requests=set()
        for (f,s,z),vv in cuts.items():
            for a,b,left,right in vv:
                for _,d,_,_ in vv:
                    for k in (0,1):requests.add(query(a,d,z,k))
        match=defaultdict(list)
        pairs=defaultdict(list)
        for (s,n),l in ordinary.items():
            q=seq(l,strict)
            for i in range(len(l)-5):
                for size in (6,7):
                    w=q[i:i+size]
                    if len(w)!=size or w not in requests:continue
                    mm=l[i:i+size]
                    if all(m.certain for m in mm):match[w].append(mm)
            us=list(units([l],'index'))
            for a,b in zip(us,us[1:]):
                if all(m.certain for m in a+b):pairs[seq(a,strict),seq(b,strict)].append(a+b)
        for z in (0,1):
            trials=[]
            for (f,s,x),vv in sorted(cuts.items()):
                if x!=z:continue
                matrix=[]
                for i,(a,b,left,right) in enumerate(vv):
                    row=[]
                    for j,(_,d,_,_) in enumerate(vv):
                        y=0
                        for k in (0,1):
                            v=query(a,d,z,k)
                            mm=[m for m in match[v] if m[0].scan!=s]
                            if mm:y+=1<<k
                            if j==i:
                                hits.append(dict(strict=int(strict),sample=f,scan=s,line=a[0].line,observed=z,proposed=k,
                                    codes=' '.join(v),last=addr(a),first=addr(b),last_box=boxes(a),first_box=boxes(b),
                                    copies=len(mm),ink=' / '.join(map(addr,mm)),box=' / '.join(map(boxes,mm))))
                        row.append(y)
                    matrix.append(row)
                    if all(m.certain for m in left+right):
                        for k in (0,1):
                            u=seq(left[:len(left)-z],strict)+('G75',)*k
                            v=seq(right,strict)
                            if not u:continue
                            mm=[m for m in pairs[u,v] if m[0].scan!=s]
                            summary.append(dict(strict=int(strict),sample=f,scan=s,line=a[0].line,observed=z,proposed=k,
                                before=' '.join(u),after=' '.join(v),last=addr(left),first=addr(right),copies=len(mm),
                                ink=' / '.join(map(addr,mm)),box=' / '.join(map(boxes,mm))))
                trials.append((f,matrix))
            for kind in ('short_only','long_only','either'):
                valid={'short_only':{1},'long_only':{2},'either':{1,2,3}}[kind]
                for sample in ['fit','check','pilot','all']:
                    matrices=[m for f,m in trials if sample in (f,'all')]
                    total=sum(map(len,matrices))
                    observed=sum(r[i] in valid for m in matrices for i,r in enumerate(m))
                    expected=sum(sum(y in valid for r in m for y in r)/len(m) for m in matrices)
                    p=adj=''
                    if sample=='all':
                        rng=Random(5407563)
                        reached=0
                        for t in range(9999):
                            h=0
                            for m in matrices:
                                ix=list(range(len(m)))
                                rng.shuffle(ix)
                                h+=sum(r[i] in valid for i,r in zip(ix,m))
                            reached+=h>=observed
                        p=(1+reached)/10000
                        adj=min(1.,12*p)
                    results.append(dict(strict=int(strict),observed=z,test=kind,sample=sample,total=total,actual=observed,
                                      expected=round(expected,3),p=p,adjusted=adj))
    save('carry-tests.tsv',results)
    save('carry-ink.tsv',hits)
    save('carry-pairs.tsv',summary)
if __name__=='__main__':main()
