"""Exploratory paired comparisons of physical endings and adjacent openings."""
from itertools import product
from .model import HERE, PARTS, book, rows, table, write, defaultdict, mean

def compare():
    rs=rows(book())
    results=[]
    for group in ['development','reserve']:
        by_scan=defaultdict(list)
        for t in table(HERE/(group+'-transitions.tsv')):
            s=int(t['scan'])
            if s in PARTS|{129,130}:continue
            row=rs[s][int(t['row'])-1]
            assert row.sites[-1].ink==int(t['ink']) and row.next.sites[0].ink==int(t['next_ink'])
            by_scan[s].append((row,float(t['end_bits']),float(t['start_bits'])))
        def vote(x,y):
            return 1 if x>y else 0 if x<y else .5
        for match in ['all','initial','extent','both']:
            values=[]
            for scan,cases in by_scan.items():
                scores=[]
                for (a,l,r),(b,u,v) in product(cases,repeat=2):
                    if not a.end or b.end:continue
                    first=a.next.sites[0].first
                    if match in ('initial','both') and (not first or first!=b.next.sites[0].first):continue
                    if match in ('extent','both') and (abs(a.sites[-1].box[2]-b.sites[-1].box[2])>100
                             or abs(len(a.sites)-len(b.sites))>5):continue
                    scores.append([vote(l,u),vote(r,v),vote(round(l+r,3),round(u+v,3))])
                if scores:values.append([len(scores),*map(mean,zip(*scores))])
            if values:
                n,*means=zip(*values)
                results.append(dict(sample=group,match=match,scans=len(n),pairs=sum(n),
                   closing=round(mean(means[0]),5),opening=round(mean(means[1]),5),both=round(mean(means[2]),5)))
    write(HERE/'closing.tsv',results)
if __name__=='__main__':compare()
