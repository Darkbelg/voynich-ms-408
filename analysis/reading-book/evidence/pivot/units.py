"""Inventory of short rows indexed as straight writing that precede another row."""
from ..model import book,rows,write,HERE
OUT=HERE/'pivot'
def main():
    ps=book()
    targets=[]
    for s,rr in rows(ps).items():
        for r in rr:
            if r.kind!='line' or len(r.sites)>8 or r.end or not r.next:continue
            t=r.next
            def span(row):
                return ' '.join(str(f(a.box[i] for a in row.sites)) for i,f in enumerate((min,min,max,max)))
            targets.append(dict(file=ps[s-1]['source'],scan=s,row=r.n,first=r.sites[0].ink,last=r.sites[-1].ink,box=span(r),following=t.sites[0].ink,next_box=span(t)))
    write(OUT/'units.tsv',targets)
if __name__=='__main__':main()
