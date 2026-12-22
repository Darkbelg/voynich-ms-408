from source import *
from collections import defaultdict, Counter
teams=['01-opening','02-plants','03-wheels','04-foldouts','05-labels','06-text']
keys=json.load(open('private/key.json'))
overlaps=defaultdict(list)
with open('private/overlap.tsv','w') as f,open('gap-audit.csv','w') as audit:
    w=csv.writer(f,delimiter='\t')
    w.writerow(['loc','team','export_row','source','source_row','reader','line','order','gap_px','side','status'])
    counts=csv.writer(audit);counts.writerow(['team','reader','rows','filled','side','zero'])
    for i,team in enumerate(teams,1):
        root='../'+team+'/'
        data=rows(root+'spans.tsv')
        assert all(int(r['scan']) in dev for r in data)
        def side(rr):
            return 'preceding' if i in (1,4,6) or i==5 and rr in ('r04','r08') else 'following'
        for rr in sorted(set(r['reader'] for r in data)):
            values=[a['gap_px'] for a in data if a['reader']==rr]
            counts.writerow([team,rr,len(values),sum(bool(v) for v in values),side(rr),values.count('0')])
        if i<4:continue
        origin=rows(root+{4:'origins.csv',5:'raw-map.tsv',6:'provenance.csv'}[i])
        assert len(origin)==len(data)
        for j,(r,o) in enumerate(zip(data,origin),2):
            assert int(o.get('export_row',o.get('merged_row')))==j
            for k in keys:
                if int(r['scan'])!=k['scan']:continue
                l,t,u,b=k['box']
                if max(l,int(r['x0']))>=min(u,int(r['x1'])) or max(t,int(r['y0']))>=min(b,int(r['y1'])):continue
                w.writerow([k['loc'],team,j,o['source'],o.get('raw_row',o.get('source_row')),r['reader'],r['line'],r['order'],r['gap_px'],side(r['reader']),r['status']])
                overlaps[k['loc']].append(r['reader'])
with open('private/regions.csv','w') as f:
    w=csv.writer(f);w.writerow(['loc','scan','group','x0','y0','x1','y1','primary','mixed','slot','withheld','overlapping_readers'])
    for k in keys:
        w.writerow([k['loc'],k['scan'],k['group'],*k['box'],k.get(str(k['role']),''),k.get('5',''),k.get('slot',''),k['held'],' '.join(sorted(set(overlaps[k['loc']])))])
print(Counter(len(set(overlaps[k['loc']])-{'lead'}) for k in keys if k['role']==6 and not k['held']))
