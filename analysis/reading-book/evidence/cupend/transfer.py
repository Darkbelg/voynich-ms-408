"""Exploratory test of spacing before a double loop away from all photographic packets."""
from .select import OUT,ROOT,table,book,rows,write
from ..model import PARTS,RESERVE
def ends(aa,codes):
    return len(aa)>=len(codes) and [a.codes for a in aa[-len(codes):]]==[(c,) for c in codes]
def main():
    ps=book()
    omit={int(z['order']) for fn in ('sources','probe-sources') for z in table(OUT/(fn+'.tsv'))}|PARTS|{129,130}
    rec=[]
    for s,rr in rows(ps).items():
        if s in omit:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.n in p.get('detachedRows',[]):continue
            for i,t in enumerate(r.sites):
                if t.codes!=(64,) or i<1:continue
                l=[a for a in r.sites[max(0,i-6):i] if a.seg==t.seg]
                if not l or l[-1].codes not in ((296,),(75,)):continue
                tail=int(l[-1].codes==(75,))
                base=l[:-1] if tail else l
                size=next((k for k in (5,3,2) if ends(base,[1,87,3,296,296][-k:])),0)
                if ends(base,[3,296,296,296]):size=4
                following=[a for a in r.sites[i+1:i+3] if a.seg==t.seg]
                gap=t.box[0]-l[-1].box[2]
                rec.append(dict(sample='reserve' if s in RESERVE else 'dev',scan=s,folio=p['label'],row=r.n,left=l[-1].ink,loop=t.ink,
                    tail=tail,size=size,extra='|'.join([' '.join(map(str,a.codes)) for a in l[-3:-1][::-1]]+['','']) if tail else '',
                    after_loop=' '.join(map(str,following[0].codes)) if following else '',same_end=int(ends(following,[57,63])),gap=gap,left_box=' '.join(map(str,l[-1].box)),
                    loop_box=' '.join(map(str,t.box)),local=str(ROOT/p['source']),yale=p['yale']))
    write(OUT/'transfer.tsv',rec)
    totals=[]
    for size in (0,2,3,4,5):
        for tail in (0,1):
            for subset in ('all','reserve','same_end'):
                sample=[t for t in rec if t['size']==size and t['tail']==tail and
                   (subset=='all' or (t['same_end'] if subset=='same_end' else t['sample']=='reserve'))]
                totals.append(dict(size=size,tail=tail,subset=subset,scans=len({t['scan'] for t in sample}),n=len(sample),
                    close=sum(t['gap']<=6 for t in sample),middle=sum(6<t['gap']<20 for t in sample),wide=sum(t['gap']>=20 for t in sample)))
    write(OUT/'transfer-counts.tsv',totals)
if __name__=='__main__':main()
