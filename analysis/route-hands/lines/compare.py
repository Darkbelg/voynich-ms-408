"""Cross-tabulate the literal calls, leaving undecided and single-row responses intact."""
from pathlib import Path
from collections import Counter
import csv
base = Path(__file__).resolve().parent
def table(path):
    with (base/path).open() as f:
        rows=list(csv.DictReader(f, delimiter='\t' if path.endswith('.tsv') else ','))
    data={r['id']:r for r in rows}
    assert sorted(data)==[f'{i:02}' for i in range(1,26)] and len(rows)==25
    return data

axes={'ink':'MG?X','layout':'RSO?','reach':'ULB?X','motion':('up','down','?')}
loc=table('locations.csv')
sites=table('sites.csv')
passes={order+str(num):table(order+'-first/'+name+'.tsv')
        for order in ['detail','context'] for num,name in enumerate(['first','second'],1)}
for reader in passes.values():
    for row in reader.values():
        assert all(row[field] in domain for field,domain in axes.items()) and row['observation']
pairs=[i for i in loc if sites[i]['selection']!='layout check']
def codes(i,axis,stage):
    return tuple(passes[r+stage][i][axis] for r in ('detail','context'))
def agreed_meet(i):
    return codes(i,'ink','2')==('M','M')
groups={'all':list(loc), 'row pairs':pairs,
        'inherited pairs':[i for i in pairs if loc[i]['panel'] in 'ABCDE'],
        'fresh pairs':[i for i in pairs if loc[i]['panel'] in 'FG'],
        'fresh nearest':[i for i in pairs if sites[i]['selection'].startswith('rows')],
        'fresh open comparisons':[i for i in pairs if sites[i]['selection'].startswith('control')],
        'agreed meetings after both views':[i for i in pairs if agreed_meet(i)]}
with (base/'comparison.csv').open('w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['id','panel','folio','x','y','selection']+[r+'_'+axis for axis in axes for r in passes])
    for i,r in loc.items():
        out.writerow([i,r['panel'],r['folio'],r['x'],r['y'],sites[i]['selection']]+[p[i][axis] for axis in axes for p in passes.values()])
with (base/'counts.txt').open('w') as f:
    print('Codes in instructions.md. Within each pair, detail-first then context-first.',file=f)
    for name,ids in groups.items():
        print('\n'+name, len(ids), ','.join(ids), file=f)
        for stage in ('1','2'):
            for axis in axes:
                counts=Counter(codes(i,axis,stage) for i in ids)
                equal=sum(n for (a,b),n in counts.items() if a==b)
                decided=sum(n for (a,b),n in counts.items() if a==b and a not in ('?','X'))
                print(f'  {stage} {axis:7} exact {equal:2}  shared definite {decided:2}   '+ '  '.join(f'{a}/{b} {n}' for (a,b),n in sorted(counts.items())),file=f)
    for order in ('detail','context'):
        print('\n'+order+' first, all changes',file=f)
        for i in loc:
            for field in axes:
                a,b=(passes[order+str(k)][i][field] for k in (1,2))
                if a!=b: print(i,field,a,'->',b,file=f)
