"""Measure the G75 to G1 association across different kinds of interval."""
from ..model import book,HERE,table,rows,PARTS,RESERVE,trans,write,distance
from collections import Counter,defaultdict
from math import sqrt
OUT=HERE/'carry'
def examples(ps):
 for s,rr in rows(ps).items():
    if s in PARTS:continue
    for i,r in enumerate(rr):
        if r.kind!='line' or r.bad:continue
        pos='first' if (i==0 or rr[i-1].end) else 'later' if rr[i-1].next==r and not rr[i-1].unsure else 'other'
        for a,b,role,l,v in r.contexts():
            if a.last not in (75,54,9,63) or not b: continue
            if role=='wrap':
                if not trans(r):continue
                role='stop' if r.end else 'wrap'
            if role not in ('line','join','wrap','stop'):continue
            plus=int(b.codes==(1,))
            if len(v)<2+plus or v[plus].codes!=(87,) or v[plus+1].seg!=b.seg or not v[plus+1].codes:continue
            d=distance(a,b,role) if role=='line' else ''
            level=role if d=='' else 'short' if -25<=d<20 else 'medium' if 20<=d<40 else 'long' if 40<=d<60 else 'extra' if 60<=d<=150 else 'exception'
            yield dict(scan=s,row=r.n,left=a.ink,opening=b.ink,ring=v[plus].ink,after=v[plus+1].ink,
                  role=role,pos=pos,d=d,band=level,prev=a.last,triangle=plus,follow=v[plus+1].first,variant=v[plus+1].ms[0][2],
                  left_box=' '.join(map(str,a.box)),right_box=' '.join(map(str,b.box)),
                  sample='reserve' if s in RESERVE else 'dev')
def stats(z,key):
    by=defaultdict(Counter)
    n=Counter()
    for t in z:
        a=t['prev']==75
        for c in n,by[key(t)]: c[a]+=1;c[a,'yes']+=t['triangle']
    w=delta=var=paired=0
    outcomes=Counter()
    for c in by.values():
        u,v=c[True],c[False]
        if not u*v:continue
        total=u+v
        x,y=c[True,'yes'],c[False,'yes']
        w+=u*v/total
        delta+=(v*x-u*y)/total
        var+=u*v*(x+y)*(total-x-y)/(total**2*(total-1))
        paired+=total
        outcomes['+' if v*x>u*y else '-' if v*x<u*y else '=']+=1
    return dict(n75=n[True],y75=n[True,'yes'],other=n[False],yes=n[False,'yes'],paired=paired,
                diff=round(delta/w,4) if w else '',score=round(delta/sqrt(var),3) if var else '',
                wins=outcomes['+'],loss=outcomes['-'],ties=outcomes['='])
def summarize(data):
    for sample in ['dev','reserve','all']:
        for after in ['G3','any']:
            ds=[t for t in data if (sample=='all' or t['sample']==sample) and (after=='any' or t['follow']==3)]
            for mode in ('page','page+next'):
                key=(lambda t:t['scan']) if mode=='page' else lambda t:(t['scan'],t['follow'],t['variant'])
                for group in ('line','short','medium','long','extra','exception','join','wrap','stop','first','later'):
                    sub=[t for t in ds if group in (t['role'],t['band']) or (group==t['pos'] and t['role']=='line')]
                    yield dict(sample=sample,after=after,mode=mode,group=group,**stats(sub,key))
if __name__=='__main__':
    data=list(examples(book()))
    write(OUT/'sites.tsv',data)
    write(OUT/'summary.tsv',list(summarize(data)))
