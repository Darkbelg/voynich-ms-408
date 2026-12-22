from inventory import *
sources={d['order']:d for d in read('design/sources.tsv')}
guides=collections.defaultdict(list)
for d in read('design/guides.tsv'):guides[d['site']].append(d)
sites=read('design/sites.tsv')
with open('inputs/coordinates.txt','w') as stream:
    for s in sites:
        for d in [s,*guides[s['site']]]:
            print(d['scan'],d['site'],d.get('ordinal','0'),d['cx'],d['cy'],d['w'],d['h'],d['angle'],sources[d['scan']]['file'],file=stream)
for i in range(0,len(sites),96):
    rows=[]
    for j,d in enumerate(sites[i:i+96]):
        rows.append(dict(sheet=i//24+1+j//24,tile=j%24+1,site=d['site'],scan=d['scan'],ink=d['ink'],cx=d['cx'],cy=d['cy'],w=d['w'],h=d['h'],angle=d['angle'],file=sources[d['scan']]['file']))
    save(f'tasks/{1+i//96:03d}.tsv',rows)
