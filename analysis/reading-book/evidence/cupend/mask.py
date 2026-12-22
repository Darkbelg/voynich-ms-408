"""Test on pages outside the new wide-gap, control and row-end readings."""
from .select import OUT,ROOT,table,book,rows,write
from ..model import PARTS,RESERVE
from collections import Counter
def candidates(ps):
    omit={int(z['order']) for z in table(OUT/'sources.tsv')}|PARTS|{129,130}
    for s,rr in rows(ps).items():
        if s in omit:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.n in p.get('detachedRows',[]):continue
            for i in range(2,len(r.sites)-1):
                a,b,x,y=r.sites[i-2:i+2]
                if a.codes!=b.codes or a.codes!=(296,) or not y.codes or a.seg!=y.seg:continue
                gap=y.box[0]-x.box[2]
                guess=75 if gap>=20 else 64 if gap<=6 and y.codes==(75,) else None
                yield dict(sample='reserve' if s in RESERVE else 'dev',scan=s,folio=p['label'],row=r.n,ink=x.ink,
                  box=' '.join(map(str,x.box)),before=b.ink,after=y.ink,y=' '.join(map(str,y.codes)),gap=gap,
                  guess=guess or '',x=' '.join(map(str,x.codes)),grade=p['evidence'][x.idx][1],local=str(ROOT/p['source']),yale=p['yale'])
def main():
    ps=book()
    z=list(candidates(ps))
    write(OUT/'mask.tsv',z)
    results=[]
    for label in ('dev','reserve'):
        full=[t for t in z if t['sample']==label and t['x']]
        dev=[t for t in z if t['sample']=='dev' and t['x']]
        for code in (75,64):
            sample=[t for t in full if t['guess']==code]
            def match(t):return t['gap']>=20 if code==75 else t['gap']<=6
            def guess(t,kind):
                freq=Counter(w['x'] for w in dev if w['scan']!=t['scan'] and (kind!='right' or t['y']==w['y']) and (kind!='gap' or match(w)))
                return freq.most_common(1)[0][0] if freq else ''
            row=dict(sample=label,rule=code,n=len(sample),scans=len({e['scan'] for e in sample}),hits=sum(t['x']==str(code) for t in sample))
            for k in ('overall','right','gap'):
                row[k]=sum(guess(t,k)==t['x'] for t in sample)
            print(row)
            results.append(row)
    write(OUT/'mask-summary.tsv',results)
    for t in z:
        if t['guess'] and not t['x']:print(t['sample'],t['scan'],t['ink'],t['y'],t['gap'],t['guess'],t['grade'])
if __name__=='__main__':main()
