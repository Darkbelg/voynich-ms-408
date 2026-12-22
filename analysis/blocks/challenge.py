"""Third section, plus the width and layout challenges."""
from transfer import *
subprocess.run(['sha256sum','-c','--quiet','design/challenge.sha256'],cwd=ROOT,check=True)
EARLY=list(range(3,114))
def sorted_rows(ns):
    for n in ns:
        rec=MAP[str(n)]
        rec['rows']=dict(sorted(rec['rows'].items(),key=lambda item:int(item[0])))
    return pages([n for n in ns if MAP[str(n)]['rows']])
def interruption(row):
    end=row.x
    for m in sorted(row.m,key=lambda m:m.box[0]):
        if m.box[0]-end>150:return True
        end=max(end,m.box[2])
    return False
def width(m):return m.box[2]-m.box[0]
def wide(row,j):return width(row.m[j])>=3*median(width(m) for m in row.m[j+1:j+6])
def clear(r):
    return r.prev.right-r.prev.x>=900 and not interruption(r) and not interruption(r.prev)
def main():
    stats=[];widecounts=[];cases=[];starts=[]
    for group,scans in [('early',EARLY),('other',OTHER),('late',TEST)]:
        data=sorted_rows(scans)
        allrows=[r for pg in data.values() for r in eligible(pg)]
        pairs=list(matches(allrows))
        if group=='late':
            stars={(int(i['scan']),int(i['row'])) for i in read(OUT/'stars.tsv')}
            for n in scans+[0]:
                these=[r for r in allrows if r.n==n or not n]
                def yes(r):return (r.n,r.i) in stars
                starts.append(dict(scan=n,hit=sum(r.restart and yes(r) for r in these),total=sum(yes(r) for r in these),
                       other=sum(r.restart and not yes(r) for r in these),n_other=sum(not yes(r) for r in these)))
        for r in allrows:
            cases.append(dict(group=group,clear=int(clear(r)),width=width(r.m[0]),wide=int(wide(r,0)) if len(r.m)>=6 else '',**desc(r)))
        for kind,subset in [('main',allrows),('unbroken',[r for r in allrows if clear(r)]),
                 ('matched',[r for pair in pairs for r in pair])]:
            stats.extend(counts(group,kind,subset))
            for yes in [True,False]:
                rows1=[r for r in subset if r.restart==yes and len(r.m)>=6]
                for pos in ['first','inside']:
                    locs=[(r,j) for r in rows1 for j in ([0] if pos=='first' else range(5,len(r.m)-5))]
                    tally=Counter((r.m[j].code=='G7',wide(r,j)) for r,j in locs)
                    widecounts.append(dict(sample=group,subset=kind,restart=int(yes),position=pos,opportunities=len(locs),
                        wide7=tally[True,True],narrow7=tally[True,False],wide_other=tally[False,True]))
    save(OUT/'replication.tsv',stats)
    save(OUT/'width.tsv',widecounts)
    save(OUT/'all-rows.tsv',cases)
    save(OUT/'local-stars.tsv',starts)
if __name__=='__main__':main()
