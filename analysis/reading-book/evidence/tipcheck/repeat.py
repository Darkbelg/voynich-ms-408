"""Replication on the remaining scans, preserving scan and outcome counts."""
from collections import Counter
from ..model import book, rows, write, table, HERE
from .continuation import test, DIR

def main():
    omitted={int(t['scan']) for t in table(DIR/'sample.tsv')}|{135,145}
    q=rows(book())
    data=[]
    for t in table(HERE/'tips/sites.tsv'):
        s,n=int(t['scan']),int(t['row'])
        if s in omitted or t['left']!='G1' or t['outcome'] not in ('G13','G75'):continue
        row=next(r for r in q[s] if r.n==n)
        i=next(i for i,v in enumerate(row.sites) if v.ink==int(t['following']))
        nearby=[]
        for v in row.sites[i+1:i+3]:
            if v.seg!=row.sites[i].seg or not v.codes:break
            nearby.append(v)
        if not nearby:continue
        first=nearby[0]
        gap=first.box[0]-row.sites[i].box[2]
        rest=nearby[1:] if first.codes==(1,) else nearby
        data.append(dict(scan=s,row=n,ink=t['ink'],end_id=t['following'],ending=t['outcome'],
                         continuous=int(t['continuous']),gap=gap,wide=int(20<=gap<=150),
                         next_id=first.ink,next_codes=first.codes,box=first.box,
                         remainder=rest[0].codes if rest else '',rest_id=rest[0].ink if rest else ''))
    write(DIR/'other-sites.tsv',data)
    results=[]
    for sub in ('all',0,1):
        for mode in ('next_codes','remainder'):
            for wide in (False,True):
                part=[dict(t,next_codes=t[mode]) for t in data if sub=='all' or t['continuous']==sub]
                results.append(dict(continuous=sub,mode=mode,**test(part,'ending',wide)))
    write(DIR/'other-scans.tsv',results)
    print(Counter((t['ending'],t['next_codes']==(1,)) for t in data))

if __name__=='__main__':main()
