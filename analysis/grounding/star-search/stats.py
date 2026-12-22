from collections import Counter,defaultdict
import csv
def rows(n):
    with open(n+'.tsv') as f: yield from csv.DictReader(f,delimiter='\t')
sites={s['site']:s for s in rows('sources')}
p={s['run']:s for s in rows('places')}
hits=defaultdict(list)
for z in rows('matches'):
    if z['different_scan']=='1':hits[z['site']].append(z)
def shown(t,mode):
    return [z for z in hits[t] if z['mode'] in mode.split('|')]
def report(prefix):
    for t,s in sites.items():
        if '.' in t or t[0] not in prefix:continue
        print(t,s['signs'],*(len(shown(t,m)) for m in ['exact|same divisions','source joined','inside','possible space','clear space','one gap','wider gap','two gaps','lookalike','source gap']),sum(z['prior_votes']=='2' for z in hits[t]))
if __name__=='__main__':report('SRVF')
