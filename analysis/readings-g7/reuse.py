"""Look for short independent label strings after a specified first guide."""
from positions import *
def groups():
    bank=defaultdict(set)
    for w in read(RES/'inscriptions.tsv'):
        if w['candidate']=='1':bank[w['kind']].add(tuple(w['seq'].split()))
    return bank
def main():
    bank=groups()
    scores=[];hits=[]
    for stage in ['fit','check']:
        for kind,words in bank.items():
            events=[]
            for r in eligible(stage):
                for i,g in enumerate(r.marks):
                    if i and g not in families['broad']:continue
                    for shift in (0,1):
                        if i and shift:continue
                        j=i+1+shift
                        if len(r.marks)-j<4:continue
                        found=[]
                        for w in sorted(words):
                            for length in (len(w),len(w)-1,len(w)+1):
                                if j+length>len(r.marks):continue
                                text=r.marks[j:j+length]
                                d=distance(w,text)
                                if not d:continue
                                found.append((d,w))
                                hits.append(dict(stage=stage,kind=kind,scan=r.n,row=r.i,star=r.star,anchor=g,
                                       position=i+1,shift=shift,mode=d,needle=' '.join(w),actual=' '.join(text),
                                       ink=' '.join(r.ink[i:j+length])))
                        events.append((r,i,g,shift,found))
            for model,fam in list(families.items())+[('G3',{'G3'})]:
                for pos,shift in [('first',0),('first',1),('inside',0)]:
                    for side in ['anchor','other']:
                        if side=='other' and pos=='inside':continue
                        for star in [1,0,'all']:
                            cases=[(r,h) for r,i,g,s,h in events if (star=='all' or r.star==star) and
                                   (i==0)==(pos=='first') and shift==s and (g in fam)==(side=='anchor')]
                            for mode,allowed in modes.items():
                                yes=[r for r,h in cases if any(d in allowed for d,w in h)]
                                keys={w for r,h in cases for d,w in h if d in allowed}
                                scores.append(dict(stage=stage,kind=kind,model=model,at=pos,shift=shift,side=side,
                                     star=star,mode=mode,hits=len(yes),n=len(cases),keys=len(keys),leaves=len({r.leaf for r in yes})))
    save(RES/'reuse.tsv',scores)
    save(RES/'reuse-hits.tsv',hits)
if __name__=='__main__':main()
