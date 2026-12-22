"""Exploratory test of a removable initial, keeping unequal run lengths separate."""
from labels import *
def main():
    pages=collect()
    records=[]
    for n,runs in pages.items():
        for w in runs.values():
            if not w.strict or '?' in w.seq:continue
            if len(w.seq) not in range(3,10):continue
            records.append(w)
    index=defaultdict(set)
    for w in records:index[w.seq].add(w.n)
    log=[]
    for w in records:
        if len(w.seq)<4:continue
        for kind,s in [('drop_first',w.seq[1:]),('drop_last',w.seq[:-1]),('whole',w.seq)]:
            found=grounding.apart(n for n in index[s] if not grounding.leaves(n)&grounding.leaves(w.n))
            log.append(dict(scan=w.n,run=w.r,initial=w.seq[0],length=len(w.seq),how=kind,
                 edge=w.before,match=int(len(found)>=2),leaves=len(found),sequence=' '.join(s)))
    save(RES/'detach.tsv',log)
    scores=[]
    for sample,match in [('all',lambda n:True),('star_pages',lambda n:n>=183 and n not in (202,203))]:
        for group in ['G7','G3','G75','G87','G1','G64','G5']:
            for method in ('drop_first','drop_last','whole'):
                cases=[d for d in log if d['initial']==group and match(d['scan']) and d['how']==method]
                for length in range(4,10):
                    sub=[d for d in cases if d['length']==length]
                    scores.append(dict(sample=sample,group=group,method=method,length=length,hits=sum(d['match'] for d in sub),n=len(sub)))
    save(RES/'length.tsv',scores)
if __name__=='__main__':main()
