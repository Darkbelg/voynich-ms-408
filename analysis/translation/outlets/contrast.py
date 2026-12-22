"""What changes when the low enclosure in the second group is admitted as an arch?"""
from refrain import *

def compare(pp):
    ll=prepare(pp,caption_list(pp))
    table=[];sites=[];joined=[];labels=[];res=[]
    for mode in ('index','trial'):
        for s,filtered in ll.items():
          for selection,lines in [('filtered',filtered),('continuous',[l for l in pp[s] if l[0].kind=='line'])]:
            raw=list(units(lines,mode))
            w=[code(u) if ok(u) else () for u in raw]
            for include in ('oval','arch','both'):
                consider={'oval':(oval,),'arch':(arch,),'both':(oval,arch)}[include]
                marked=[i for i,x in enumerate(w) if x==E or x in consider]
                for n in (5,7):
                    hits=[]
                    for j in range(len(marked)-n+1):
                        ix=marked[j:j+n]
                        if ix[-1]-ix[0]>=130 or not all((w[i]==E)==(k%2==0) for k,i in enumerate(ix)):continue
                        hits.append(ix)
                    if hits or s in (139,140,150):
                        table.append(dict(mode=mode,selection=selection,compare=include,n=n,scan=s,times=len(hits),
                            windows=' / '.join(string(str(raw[i][0].ink) for i in ix) for ix in hits)))
            if selection=='filtered':continue
            for l in lines:
                U=list(units([l],mode));z=[code(u) if ok(u) else () for u in U]
                for j,q in enumerate(z):
                    if q not in (arch,oval):continue
                    a=z[j-1] if j else ()
                    b=z[j+1] if j+1<len(z) else ()
                    if b[:1]==('G63',) and len(b)==2 and b[1].startswith('G13.'):
                        sites.append(dict(mode=mode,opening=q[-2],previous=string(a),one_cup=int(a==E),slants=b[1],**loc(U[j]+U[j+1])))
                    if unraised(b)!=short:continue
                    end=j+2
                    while end+1<len(z) and z[end] in (oval,arch) and unraised(z[end+1])==short:end+=2
                    if end>j+2:joined.append(dict(mode=mode,number=(end-j)//2,**loc(sum(U[j:end],[]))))
        for r in rows(D/'refrain-ink.tsv'):
            if r['mode']==mode and r['opening']=='G57':labels.append(r)
        for t in (0,1):
            tset=[r for r in labels if r['mode']==mode and int(r['ring'])==t]
            res.append(dict(mode=mode,extra_ring=t,sites=len(tset),marked=sum(r['bar']=='G5' for r in tset),
                both_sides=sum(bool(r['before_labels'] and r['after_labels']) for r in tset),
                any_side=sum(bool(r['before_labels'] or r['after_labels']) for r in tset)))
    put('sensitivity',table);put('returns',sites);put('back-to-back',joined);put('refrain-counts',res)
if __name__=='__main__':compare(pages())
