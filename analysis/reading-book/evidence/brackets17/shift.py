"""Exploratory displacement of the putative opening within the same line."""
from .score import *
def main():
    data=list(map(parse,table(OUT/'windows.tsv')))
    by={(a['scan'],a['row'],a['i']):a for a in data if a['kind']=='gap'}
    results=[]
    for a in by.values():
        if a['px']<15 or a['initial'] not in (3,7):continue
        for d in (1,2,3,5):
            n=[by.get((a['scan'],a['row'],a['i']+diff)) for diff in (-d,d)]
            if None in n:continue
            val=dict(panel=a['panel'],scan=a['scan'],row=a['row'],ink=a['ink'],star=a['star'],d=d,
                       before=n[0]['ink'],after=n[1]['ink'],widest=int(all(u['px']<a['px'] for u in n)))
            for key in SCORES:
                val[key]=mean(compare(a[key],u[key]) for u in n)
            results.append(val)
    write(OUT/'shift.tsv',results)
    final=[]
    for panel in ['fitted','reserve','all']:
        for d in (1,2,3,5):
            for wide in (False,True):
                v=[t for t in results if t['d']==d and (not wide or t['widest']) and panel in ('all',t['panel'])]
                g=defaultdict(list)
                for t in v:g[t['scan']].append(t)
                z=dict(panel=panel,d=d,widest=int(wide),n=len(v),scans=len(g))
                for k in SCORES:z[k]=round(mean(mean(a[k] for a in group) for group in g.values()),5)
                final.append(z)
    write(OUT/'offsets.tsv',final)
if __name__=='__main__':main()
