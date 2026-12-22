"""Remove the assumption that only one or two unbarred cups can occur."""
from ..model import book,rows,write,table,fold,PARTS
from .prepare import OUT
from collections import Counter,defaultdict
from itertools import combinations

def main():
    cut={int(t['fold']):float(t['cut']) for t in table(OUT/'independent/geometry-scores.tsv') if t['measure']=='shift'}
    cases=[]
    for scan,rr in rows(book()).items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:continue
        for r in rr:
            if r.bad or r.kind!='line':continue
            u=r.sites
            for i,a in enumerate(u):
                if a.codes!=(3,):continue
                prefix=0
                if i and u[i-1].seg==a.seg and u[i-1].codes==(87,):
                    prefix=1+int(i>=2 and u[i-2].seg==a.seg and u[i-2].codes==(1,))
                for j in range(i+1,min(i+5,len(u)-1)):
                    b=u[j]
                    if u[j+1].seg!=a.seg or b.codes!=(64,) or u[j+1].codes!=(75,):continue
                    mid=u[i+1:j]
                    width=(b.box[0]+b.box[2])/2-.25*a.box[0]-.75*a.box[2]
                    pred=1+int(width>cut[fold(scan)])
                    seq=tuple(g for s in mid for g in s.codes)
                    cat='unknown' if any(not s.codes for s in mid) else str(len(seq)) if set(seq)<={296} else 'other'
                    cases.append(dict(scan=scan,row=r.n,fold=fold(scan),prefix=prefix,shaft=a.ink,loop=b.ink,middle=' '.join(str(t.ink) for t in mid),
                       groups=' '.join('+'.join('G'+str(g) for g in t.codes) or '?' for t in mid),category=cat,width=width,prediction=pred,correct=int(cat==str(pred))))
                    break
    write(OUT/'transfer.tsv',cases)
    for prefix in [2,1,0]:
        for reserve in [False,True]:
            g=[t for t in cases if t['prefix']==prefix and (t['fold']==0)==reserve]
            known=[t for t in g if t['category']!='unknown']
            print(prefix,reserve,Counter(t['category'] for t in g),sum(t['correct'] for t in known),len(known),Counter(t['groups'] for t in known if t['category']=='other').most_common(4))
    # Compare unlike counts with similar widths on the same scan.
    ctx={int(t['shaft']):float(t['p_both']) for t in table(OUT/'predictions.tsv') if t['ending']=='pair' and t['prefix']=='1'}
    byscan=defaultdict(list)
    for t in cases:
        if t['shaft'] in ctx:byscan[t['scan']].append(t)
    pairs=[]
    for scan,g in byscan.items():
        for l,r in combinations(g,2):
            if l['category']==r['category']:continue
            if l['category']=='2':l,r=r,l
            delta=r['width']-l['width']
            diff=ctx[r['shaft']]-ctx[l['shaft']]
            pairs.append(dict(scan=scan,one=l['shaft'],two=r['shaft'],delta=delta,diff=round(diff,6),right=.5 if diff==0 else int(diff>0)))
    for field in ('width','raw'):
        for res in (False,True):
            group=[p for p in pairs if (fold(p['scan'])==0)==res and (abs(p['delta'])<=3 or field=='raw')]
            print(field,res,len(group),sum(t['right'] for t in group),len(set(t['scan'] for t in group)))
    write(OUT/'paired-context.tsv',pairs)
if __name__=='__main__':main()
